# TECARTE

## 작업 기록 체계
모든 작업을 기록하고, 매주 핵심만 추려 AI가 다음 작업에 바로 쓰게 만드는 기록 습관.

| 파일 | 역할 |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | 세션마다 자동 로드되는 규칙 요약 + 핵심 기억 |
| [`records/PROMPT.md`](records/PROMPT.md) | 기록 방식 프롬프트 (작업 기록 / 주간 정리 / 작업 시작) |
| [`records/RULES.md`](records/RULES.md) | 기록 규칙·주간 정리 절차 상세 |
| [`records/MEMORY.md`](records/MEMORY.md) | 주간 정리로 쌓이는 핵심 기억 |
| `records/logs/` → `records/weekly/` → `records/archive/` | 작업 기록 → 주간 정리본 → 원본 보관 |
| [`scripts/records.py`](scripts/records.py) | `new` · `status` · `collect` · `archive` 도우미 |
