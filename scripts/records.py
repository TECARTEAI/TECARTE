#!/usr/bin/env python3
"""내 기록 폴더(records/) 도우미 — 규칙은 AGENTS.md, 주간 절차는 records/WEEKLY_REVIEW.md.

사용법 (저장소 루트에서):
  python3 scripts/records.py new "작업 제목" [--tags 태그1,태그2]
        → records/inbox/ 에 작업 기록 파일을 양식으로 만들고 경로 출력
  python3 scripts/records.py status
        → 오늘 날짜·주차, inbox 현황, 노트 수, 주간 정리 필요 여부
  python3 scripts/records.py collect
        → 모든 원격 브랜치의 records/inbox/ 에서 아직 raw/ 에 없는 파일을 로컬 inbox 로 모음
  python3 scripts/records.py archive [YYYY-Www] [--only 경로 ...]
        → inbox 파일을 raw/ 로 이동 (작업 기록: raw/sessions/<기록 주차>/, 자료: raw/materials/<주차>/)
          주차 기본값은 지난주. --only 로 일부만 옮길 수 있음 (처리 못 한 자료는 inbox 에 남김)
  python3 scripts/records.py lint
        → 노트 점검: 끊긴 [[링크]], 목차에서 닿지 않는 노트, notes/ 하위 폴더, memory.md 길이
  python3 scripts/records.py hook-session-start   (SessionStart 훅)
  python3 scripts/records.py hook-stop            (Stop 훅)

날짜·주차는 한국 시간(KST, UTC+9), ISO 주차(월~일) 기준.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

KST = dt.timezone(dt.timedelta(hours=9), "KST")
ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parent.parent)
REC = ROOT / "records"
INBOX = REC / "inbox"
RAW = REC / "raw"
NOTES = REC / "notes"
WEEKLY = REC / "weekly"
MEMORY = REC / "memory.md"
TEMPLATE = REC / "templates" / "session-log.md"
MARKER = ROOT / ".claude" / ".session-start"

MEMORY_MAX_LINES = 100
LOG_NAME_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})_(\d{4})_.+\.md$")
WEEK_RE = re.compile(r"^(\d{4})-W(\d{2})$")
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
CODE_RE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
SKIP_NAMES = {".gitkeep", ".DS_Store"}


# ---------------------------------------------------------------- 공통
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


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)


def git_bytes(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True).stdout


def current_branch() -> str:
    return git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip() or "unknown"


def slugify(title: str) -> str:
    s = re.sub(r"[\\/:*?\"<>|#%&{}$!'`@=+\s]+", "-", title.strip()).strip("-.")
    return s[:40] or "task"


def files_under(d: Path) -> list[Path]:
    if not d.exists():
        return []
    return sorted(p for p in d.rglob("*") if p.is_file() and p.name not in SKIP_NAMES)


def is_session_log(p: Path) -> bool:
    return p.parent == INBOX and bool(LOG_NAME_RE.match(p.name))


def log_week(p: Path) -> str:
    return week_id(dt.date.fromisoformat(LOG_NAME_RE.match(p.name).group(1)))


def blob_id(data: bytes) -> str:
    """git 과 같은 방식의 blob 해시 — ls-tree 결과와 바로 비교하기 위해."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def notes() -> dict[str, Path]:
    return {p.stem: p for p in sorted(NOTES.glob("*.md"))} if NOTES.exists() else {}


# ---------------------------------------------------------------- new
def cmd_new(args: list[str]) -> None:
    tags = ""
    if "--tags" in args:
        i = args.index("--tags")
        tags = args[i + 1] if i + 1 < len(args) else ""
        args = args[:i] + args[i + 2:]
    title = " ".join(args).strip() or "작업"
    t = now()
    INBOX.mkdir(parents=True, exist_ok=True)
    base = f"{t:%Y-%m-%d_%H%M}_{slugify(title)}"
    path = INBOX / f"{base}.md"
    n = 2
    while path.exists():
        path = INBOX / f"{base}-{n}.md"
        n += 1
    tpl = TEMPLATE.read_text(encoding="utf-8") if TEMPLATE.exists() else "# {{TITLE}}\n"
    body = (
        tpl.replace("{{TITLE}}", title)
        .replace("{{DATETIME}}", f"{t:%Y-%m-%d %H:%M} KST")
        .replace("{{WEEK}}", week_id(t.date()))
        .replace("{{BRANCH}}", current_branch())
        .replace("{{TAGS}}", ", ".join(x.strip() for x in tags.split(",") if x.strip()))
    )
    path.write_text(body, encoding="utf-8")
    print(path.relative_to(ROOT))


# ---------------------------------------------------------------- status
def status_lines() -> tuple[list[str], bool]:
    t = now()
    cur = week_id(t.date())
    items = files_under(INBOX)
    logs = [p for p in items if is_session_log(p)]
    materials = [p for p in items if not is_session_log(p)]
    by_week: dict[str, int] = {}
    for p in logs:
        by_week[log_week(p)] = by_week.get(log_week(p), 0) + 1
    reviewed = sorted(p.stem for p in WEEKLY.glob("*.md") if WEEK_RE.match(p.stem)) if WEEKLY.exists() else []
    # 보고서(weekly/<주차>.md)가 있으면 노트 정리는 끝난 것 — inbox에 남은 건 raw 보관만 기다리는 기록
    overdue = sorted(w for w in by_week if w < cur and w not in reviewed)
    pending_archive = sorted(w for w in by_week if w < cur and w in reviewed)
    mem_lines = len(MEMORY.read_text(encoding="utf-8").splitlines()) if MEMORY.exists() else 0
    lines = [
        f"오늘(KST): {t:%Y-%m-%d %a %H:%M} · 이번 주차: {cur}",
        f"마지막 주간 정리: {reviewed[-1] if reviewed else '아직 없음'} · 노트 {len(notes())}개 · memory.md {mem_lines}줄",
        "inbox: 작업 기록 " + (", ".join(f"{w} {n}건" for w, n in sorted(by_week.items())) or "0건")
        + f" · 자료 {len(materials)}건",
    ]
    if mem_lines > MEMORY_MAX_LINES:
        lines.append(f"⚠ memory.md가 {MEMORY_MAX_LINES}줄을 넘음 → 주간 정리 때 합치거나 노트로 옮길 것")
    if pending_archive:
        lines.append(
            f"✓ {', '.join(pending_archive)}: 노트 정리 끝남 · raw/ 보관 대기 (다시 노트로 만들지 않음) "
            "→ 해당 주 weekly 보고서의 '확인 부탁' 참고"
        )
    due = bool(overdue)
    if due:
        lines.append(
            f"⚠ WEEKLY REVIEW DUE: {', '.join(overdue)} 작업 기록이 아직 정리되지 않음 "
            "→ records/WEEKLY_REVIEW.md 절차를 먼저 수행할 것"
        )
    return lines, due


def cmd_status(_: list[str]) -> None:
    print("\n".join(status_lines()[0]))


# ---------------------------------------------------------------- collect
def cmd_collect(_: list[str]) -> None:
    fetch = git("fetch", "origin", "--prune", "--quiet")
    if fetch.returncode != 0:
        print(f"(경고) git fetch 실패 — 로컬에 있는 브랜치만 확인: {fetch.stderr.strip()[:200]}")
    refs = ["HEAD"] + [
        r for r in git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin").stdout.split()
        if not r.endswith("/HEAD")
    ]
    # 이미 가진 내용(raw/ 와 로컬 inbox/) 의 해시 — 같은 내용은 다시 모으지 않는다
    known = {blob_id(p.read_bytes()) for p in files_under(RAW) + files_under(INBOX)}
    INBOX.mkdir(parents=True, exist_ok=True)
    added: list[str] = []
    for ref in refs:
        # -z: 한글 파일명이 따옴표·8진수로 이스케이프되지 않게. 형식: "<mode> blob <oid>\t<path>"
        for entry in filter(None, git("ls-tree", "-r", "-z", ref, "--", "records/inbox/").stdout.split("\0")):
            meta, rel = entry.split("\t", 1)
            oid = meta.split()[2]
            if Path(rel).name in SKIP_NAMES or oid in known:
                continue
            dest = ROOT / rel
            if dest.exists():  # 같은 이름, 다른 내용 → 브랜치 이름을 붙여 따로 둔다
                dest = dest.with_name(f"{dest.stem}.from-{slugify(ref.replace('/', '-'))}{dest.suffix}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(git_bytes("cat-file", "blob", oid))
            known.add(oid)
            added.append(f"{dest.relative_to(ROOT)}  ← {ref}")
    print(f"확인한 브랜치 {len(refs)}개 · 새로 모은 파일 {len(added)}개")
    for a in added:
        print(f"  + {a}")
    items = files_under(INBOX)
    print(f"정리할 inbox 파일 {len(items)}개:")
    for p in items:
        print(f"  - {p.relative_to(ROOT)}{'' if is_session_log(p) else '  (자료)'}")


# ---------------------------------------------------------------- archive
def move(src: Path, dest: Path) -> str:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        if dest.read_bytes() == src.read_bytes():
            git("rm", "-q", "--ignore-unmatch", str(src))
            if src.exists():
                src.unlink()
            return f"중복 제거: {src.relative_to(ROOT)} (raw에 같은 파일 있음)"
        base, n = dest, 2
        while dest.exists():
            dest = base.with_name(f"{base.stem}-{n}{base.suffix}")
            n += 1
    if git("ls-files", "--error-unmatch", str(src)).returncode == 0:
        r = git("mv", str(src), str(dest))
        if r.returncode != 0:
            sys.exit(r.stderr)
    else:
        src.rename(dest)
    return f"보관: {src.relative_to(ROOT)} → {dest.relative_to(ROOT)}"


def cmd_archive(args: list[str]) -> None:
    only: list[Path] | None = None
    if "--only" in args:
        i = args.index("--only")
        only = [(ROOT / a).resolve() for a in args[i + 1:]]
        args = args[:i]
    wid = args[0] if args else prev_week_id()
    week_range(wid)  # 형식 검사
    items = files_under(INBOX)
    if only is not None:
        items = [p for p in items if p.resolve() in only]
    for p in items:
        if is_session_log(p):
            dest = RAW / "sessions" / log_week(p) / p.name
        else:
            dest = RAW / "materials" / wid / p.relative_to(INBOX)
        print(move(p, dest))
    if not items:
        print("inbox 에 옮길 파일 없음")


# ---------------------------------------------------------------- lint
def cmd_lint(_: list[str]) -> None:
    problems = 0
    all_notes = notes()
    subdirs = [d for d in NOTES.iterdir() if d.is_dir()] if NOTES.exists() else []
    for d in subdirs:
        problems += 1
        print(f"하위 폴더 금지: {d.relative_to(ROOT)} → 노트를 notes/ 바로 아래로")
    links: dict[str, set[str]] = {}
    for name, p in all_notes.items():
        text = CODE_RE.sub("", p.read_text(encoding="utf-8"))  # `[[예시]]` 같은 코드 표기는 링크 아님
        targets = {m.strip() for m in LINK_RE.findall(text)}
        links[name] = targets
        for t in sorted(targets - set(all_notes)):
            problems += 1
            print(f"끊긴 링크: [[{t}]] (in {p.name})")
    # index 에서 링크를 따라 닿는 노트
    reached, stack = set(), ["index"] if "index" in all_notes else []
    while stack:
        n = stack.pop()
        if n in reached:
            continue
        reached.add(n)
        stack.extend(t for t in links.get(n, ()) if t in all_notes)
    for name in sorted(set(all_notes) - reached):
        problems += 1
        print(f"목차에서 닿지 않음: {name}.md → index.md 나 주제 목차에 등록")
    if MEMORY.exists():
        n = len(MEMORY.read_text(encoding="utf-8").splitlines())
        if n > MEMORY_MAX_LINES:
            problems += 1
            print(f"memory.md {n}줄 > {MEMORY_MAX_LINES}줄 → 합치거나 노트로 옮기기")
    print(f"노트 {len(all_notes)}개 점검 · 문제 {problems}건")


# ---------------------------------------------------------------- hooks
def cmd_hook_session_start(_: list[str]) -> None:
    try:
        MARKER.parent.mkdir(parents=True, exist_ok=True)
        MARKER.write_text(str(now().timestamp()), encoding="utf-8")
    except OSError:
        pass
    lines, _ = status_lines()
    print("\n".join([
        "[내 기록] 지침: AGENTS.md · 나에 대해: records/memory.md · 노트 목차: records/notes/index.md",
        "· 작업이 끝나면 결과 보고 전에: python3 scripts/records.py new \"작업 제목\" → 정한 것과 이유 / 헷갈린 것 / 고친 이유 → 커밋·push",
        "· 사용자가 고쳐 주면(\"아니, 그게 아니야\") 이유와 함께 memory.md에 바로 적는다.",
        *("· " + s for s in lines),
    ]))


def latest_work_mtime(since: float) -> float:
    """records/ 밖 파일을 마지막으로 고친 시각 (미커밋 변경 + 세션 시작 뒤 커밋된 파일의 mtime).
    커밋 시각이 아니라 파일 수정 시각을 쓰므로, 기록 후 커밋만 해서는 알림이 뜨지 않는다."""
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
    committed = git("log", f"--since=@{int(since)}", "--name-only", "-z", "--format=",
                    "--", ".", ":(exclude)records").stdout.split("\0")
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
        return  # 이미 한 번 알렸음 → 반복 방지
    try:
        session_start = float(MARKER.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return
    work = latest_work_mtime(session_start)
    latest_log = max((p.stat().st_mtime for p in INBOX.glob("*.md") if is_session_log(p)), default=0.0)
    if work > session_start and work > latest_log + 1:
        print(json.dumps({
            "decision": "block",
            "reason": (
                "[내 기록] 이번 세션에서 records/ 밖 파일을 고쳤는데 그 뒤 작업 기록이 없습니다. "
                "작업이 끝났다면 `python3 scripts/records.py new \"작업 제목\"`으로 기록하고(같은 작업이면 기존 기록 갱신) "
                "커밋·push하세요. 아직 작업 중간이면 그대로 응답을 마쳐도 됩니다."
            ),
        }, ensure_ascii=False))


COMMANDS = {
    "new": cmd_new,
    "status": cmd_status,
    "collect": cmd_collect,
    "archive": cmd_archive,
    "lint": cmd_lint,
    "hook-session-start": cmd_hook_session_start,
    "hook-stop": cmd_hook_stop,
}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        sys.exit(1)
    COMMANDS[sys.argv[1]](sys.argv[2:])
