#!/usr/bin/env python3
"""작업 기록 체계 도우미 (records/RULES.md 참고).

사용법 (저장소 루트에서):
  python3 scripts/records.py new "작업 제목" [--tags 태그1,태그2]
        → records/logs/ 에 오늘 날짜의 작업 기록 파일을 템플릿으로 만들고 경로를 출력
  python3 scripts/records.py status
        → 오늘 날짜/주차, 미정리 기록, 주간 정리 필요 여부 출력
  python3 scripts/records.py collect [YYYY-Www]
        → 모든 원격 브랜치에서 해당 주차(기본: 지난주) 기록을 records/logs/ 로 모으고 목록 출력
  python3 scripts/records.py archive YYYY-Www
        → 해당 주차 기록을 records/archive/YYYY-Www/ 로 이동 (삭제하지 않음)
  python3 scripts/records.py hook-session-start   (SessionStart 훅용)
  python3 scripts/records.py hook-stop            (Stop 훅용)

날짜·주차는 모두 한국 시간(KST, UTC+9) / ISO 주차(월~일) 기준.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

KST = dt.timezone(dt.timedelta(hours=9), "KST")
ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parent.parent)
REC = ROOT / "records"
LOGS = REC / "logs"
WEEKLY = REC / "weekly"
ARCHIVE = REC / "archive"
TEMPLATE = REC / "templates" / "task-log.md"
MARKER = ROOT / ".claude" / ".session-start"

LOG_NAME_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})_(\d{4})_.+\.md$")
WEEK_RE = re.compile(r"^(\d{4})-W(\d{2})$")


# ---------------------------------------------------------------- 공통 함수
def now() -> dt.datetime:
    return dt.datetime.now(KST)


def week_id(d: dt.date) -> str:
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def week_range(wid: str) -> tuple[dt.date, dt.date]:
    m = WEEK_RE.match(wid)
    if not m:
        sys.exit(f"주차 형식이 잘못됨: {wid} (예: 2026-W49)")
    monday = dt.date.fromisocalendar(int(m.group(1)), int(m.group(2)), 1)
    return monday, monday + dt.timedelta(days=6)


def prev_week_id() -> str:
    return week_id((now() - dt.timedelta(days=7)).date())


def log_week(name: str) -> str | None:
    m = LOG_NAME_RE.match(name)
    if not m:
        return None
    return week_id(dt.date.fromisoformat(m.group(1)))


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)


def current_branch() -> str:
    out = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    return out or "unknown"


def slugify(title: str) -> str:
    s = re.sub(r"[\\/:*?\"<>|#%&{}$!'`@=+\s]+", "-", title.strip()).strip("-.")
    return s[:40] or "task"


def reviewed_weeks() -> list[str]:
    if not WEEKLY.exists():
        return []
    return sorted(p.stem for p in WEEKLY.glob("*.md") if WEEK_RE.match(p.stem))


def pending_logs() -> dict[str, list[Path]]:
    """records/logs/ 에 남아 있는(아직 정리 안 된) 기록을 주차별로."""
    out: dict[str, list[Path]] = {}
    if LOGS.exists():
        for p in sorted(LOGS.glob("*.md")):
            w = log_week(p.name)
            if w:
                out.setdefault(w, []).append(p)
    return out


# ---------------------------------------------------------------- 명령
def cmd_new(args: list[str]) -> None:
    tags = ""
    if "--tags" in args:
        i = args.index("--tags")
        tags = args[i + 1] if i + 1 < len(args) else ""
        args = args[:i] + args[i + 2:]
    title = " ".join(args).strip() or "작업"
    t = now()
    LOGS.mkdir(parents=True, exist_ok=True)
    base = f"{t:%Y-%m-%d_%H%M}_{slugify(title)}"
    path = LOGS / f"{base}.md"
    n = 2
    while path.exists():
        path = LOGS / f"{base}-{n}.md"
        n += 1
    tpl = TEMPLATE.read_text(encoding="utf-8") if TEMPLATE.exists() else "# {{TITLE}}\n"
    tag_list = ", ".join(x.strip() for x in tags.split(",") if x.strip())
    body = (
        tpl.replace("{{TITLE}}", title)
        .replace("{{DATETIME}}", f"{t:%Y-%m-%d %H:%M} KST")
        .replace("{{WEEK}}", week_id(t.date()))
        .replace("{{BRANCH}}", current_branch())
        .replace("{{TAGS}}", tag_list)
    )
    path.write_text(body, encoding="utf-8")
    print(path.relative_to(ROOT))


def status_lines() -> tuple[list[str], bool]:
    t = now()
    cur = week_id(t.date())
    reviewed = reviewed_weeks()
    pend = pending_logs()
    overdue = sorted(w for w in pend if w < cur)
    lines = [
        f"오늘(KST): {t:%Y-%m-%d %a %H:%M} · 이번 주차: {cur}",
        f"마지막 주간 정리: {reviewed[-1] if reviewed else '아직 없음'}",
        "미정리 기록: " + (", ".join(f"{w} {len(v)}건" for w, v in sorted(pend.items())) or "없음"),
    ]
    due = bool(overdue)
    if due:
        lines.append(
            f"⚠ WEEKLY REVIEW DUE: {', '.join(overdue)} 기록이 아직 정리되지 않음 "
            "→ records/RULES.md 의 '주간 정리 절차'를 먼저 수행할 것"
        )
    return lines, due


def cmd_status(_: list[str]) -> None:
    lines, _ = status_lines()
    print("\n".join(lines))


def cmd_collect(args: list[str]) -> None:
    wid = args[0] if args else prev_week_id()
    start, end = week_range(wid)
    fetch = git("fetch", "origin", "--prune", "--quiet")
    if fetch.returncode != 0:
        print(f"(경고) git fetch 실패 — 로컬에 있는 브랜치만 확인합니다: {fetch.stderr.strip()[:200]}")
    refs = ["HEAD"] + [
        r for r in git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin").stdout.split()
        if not r.endswith("/HEAD")
    ]
    LOGS.mkdir(parents=True, exist_ok=True)
    collected: list[str] = []
    for ref in refs:
        # -z: 한글 파일명이 따옴표·8진수로 이스케이프되지 않게
        names = git("ls-tree", "-r", "-z", "--name-only", ref, "--", "records/logs/").stdout.split("\0")
        for rel in filter(None, names):
            name = Path(rel).name
            m = LOG_NAME_RE.match(name)
            if not m or not (start <= dt.date.fromisoformat(m.group(1)) <= end):
                continue
            if (ARCHIVE / wid / name).exists():
                continue  # 이미 정리·보관된 기록 (오래된 브랜치에 남아 있는 사본)
            content = git("show", f"{ref}:{rel}").stdout
            dest = LOGS / name
            if dest.exists():
                if dest.read_text(encoding="utf-8") == content:
                    if rel not in collected:
                        collected.append(rel)
                    continue
                # 같은 이름, 다른 내용 → 브랜치 이름을 붙여 별도 보관
                dest = LOGS / f"{dest.stem}.from-{slugify(ref.replace('/', '-'))}.md"
                if dest.exists():
                    continue
            dest.write_text(content, encoding="utf-8")
            collected.append(f"{dest.relative_to(ROOT)}  ← {ref}")
    already = sorted(
        str(p.relative_to(ROOT)) for p in pending_logs().get(wid, [])
    )
    print(f"[{wid}] {start} ~ {end} · 대상 브랜치 {len(refs)}개")
    print(f"정리 대상 기록 {len(already)}건:")
    for a in already:
        print(f"  - {a}")
    if not already:
        print("  (없음 — 이번 주 기록이 없으면 weekly 파일에 '기록 없음'만 남긴다)")


def cmd_archive(args: list[str]) -> None:
    if not args:
        sys.exit("사용법: records.py archive YYYY-Www")
    wid = args[0]
    week_range(wid)  # 형식 검사
    files = pending_logs().get(wid, [])
    dest_dir = ARCHIVE / wid
    dest_dir.mkdir(parents=True, exist_ok=True)
    for p in files:
        dest = dest_dir / p.name
        if dest.exists() and dest.read_bytes() == p.read_bytes():
            # 이미 같은 파일이 보관돼 있음 → logs 쪽 중복본만 정리 (정보 손실 없음)
            git("rm", "-q", "--ignore-unmatch", str(p))
            if p.exists():
                p.unlink()
            print(f"중복 제거: {p.relative_to(ROOT)} (archive에 동일본 있음)")
            continue
        tracked = git("ls-files", "--error-unmatch", str(p)).returncode == 0
        if tracked:
            r = git("mv", str(p), str(dest))
            if r.returncode != 0:
                sys.exit(r.stderr)
        else:
            p.rename(dest)
        print(f"보관: {p.relative_to(ROOT)} → {dest.relative_to(ROOT)}")
    if not files:
        print(f"{wid}: logs/ 에 옮길 기록 없음")


def cmd_hook_session_start(_: list[str]) -> None:
    try:
        MARKER.parent.mkdir(parents=True, exist_ok=True)
        MARKER.write_text(str(now().timestamp()), encoding="utf-8")
    except OSError:
        pass
    lines, _ = status_lines()
    msg = [
        "[작업 기록 체계] 이 저장소는 모든 작업을 기록한다 (CLAUDE.md, records/RULES.md).",
        "· 작업 하나를 끝내면 결과 보고 전에: python3 scripts/records.py new \"작업 제목\" → 템플릿 채우기 → 커밋·푸시",
        "· 다음에도 쓸 내용엔 ★ 표시. 비밀번호·토큰·개인정보는 기록 금지.",
        *("· " + s for s in lines),
    ]
    print("\n".join(msg))


def latest_work_mtime(since: float) -> float:
    """records/ 밖 파일을 마지막으로 고친 시각.

    대상: 미커밋 변경 파일 + 세션 시작 뒤 커밋에 포함된 파일. 커밋 시각이 아니라
    파일 수정 시각(mtime)을 쓰므로, 기록을 쓴 뒤 커밋만 해서는 알림이 뜨지 않는다.
    """
    paths: set[str] = set()
    parts = git("status", "--porcelain", "-z", "--untracked-files=all").stdout.split("\0")
    i = 0
    while i < len(parts):
        e = parts[i]
        i += 1
        if len(e) < 4:
            continue
        if e[0] in "RC":
            i += 1  # -z 형식: 이름 변경은 다음 항목이 원래 경로
        paths.add(e[3:])
    committed = git(
        "log", f"--since=@{int(since)}", "--name-only", "-z", "--format=",
        "--", ".", ":(exclude)records",
    ).stdout.split("\0")
    paths.update(p.strip("\n") for p in committed if p.strip("\n"))
    latest = 0.0
    for path in paths:
        if path.startswith("records/") or path.startswith(".claude/.session-start"):
            continue
        fp = ROOT / path
        if fp.exists():
            latest = max(latest, fp.stat().st_mtime)
    return latest


def cmd_hook_stop(_: list[str]) -> None:
    raw = sys.stdin.read() if not sys.stdin.isatty() else ""
    try:
        data = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        data = {}
    if data.get("stop_hook_active"):
        return  # 이미 한 번 알렸음 → 무한 반복 방지
    try:
        session_start = float(MARKER.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return
    work = latest_work_mtime(session_start)
    logs = [p.stat().st_mtime for p in LOGS.glob("*.md")] if LOGS.exists() else []
    latest_log = max(logs, default=0.0)
    if work > session_start and work > latest_log + 1:
        print(json.dumps({
            "decision": "block",
            "reason": (
                "[작업 기록 체계] 이번 세션에서 records/ 밖의 파일 작업이 있었는데, 그 뒤로 작업 기록이 없습니다. "
                "작업이 끝났다면 `python3 scripts/records.py new \"작업 제목\"`으로 기록 파일을 만들고 "
                "(같은 작업의 연속이면 기존 기록 파일을 갱신) 채운 뒤 커밋·푸시하세요. "
                "아직 작업 중간이라 기록할 단계가 아니면 그대로 응답을 마쳐도 됩니다."
            ),
        }, ensure_ascii=False))


COMMANDS = {
    "new": cmd_new,
    "status": cmd_status,
    "collect": cmd_collect,
    "archive": cmd_archive,
    "hook-session-start": cmd_hook_session_start,
    "hook-stop": cmd_hook_stop,
}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        sys.exit(1)
    COMMANDS[sys.argv[1]](sys.argv[2:])
