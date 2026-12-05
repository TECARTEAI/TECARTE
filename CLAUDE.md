# TECARTE — Claude Code 지침

공통 지침은 AGENTS.md (다른 AI도 같은 파일을 읽는다). Claude 전용 사항만 여기에 둔다.

@AGENTS.md

## Claude Code 전용
- 세션 시작 훅이 오늘 날짜·주차·inbox 현황·주간 정리 필요 여부(`⚠ WEEKLY REVIEW DUE`)를 알려 준다. DUE면 `records/WEEKLY_REVIEW.md`부터 수행한다.
- Stop 훅: records/ 밖 파일을 고친 뒤 작업 기록이 없으면 응답을 끝내기 전에 한 번 알린다.
- `records/raw/`는 권한 규칙으로 편집이 막혀 있다 (원본 보호).
- 기록을 커밋한 뒤에는 **현재 작업 브랜치로 push**한다 (클라우드 컨테이너는 사라짐).

## 나에 대해 (memory)
@records/memory.md
