# TECARTE

## 내 기록 (놀리지 베이스)
AI와 한 작업에서 **나만 가진 것**(결정과 이유, 과정, 취향)을 문서로 쌓아, 어떤 AI로 바꿔도 나를 알고 시작하게 만드는 폴더.
근거: 네이티 「한 달 만에 내 AI를 180도 바꾸는 습관」 → [`records/PROMPT.md`](records/PROMPT.md)

```
매 작업 끝 ─▶ records/inbox/ (작업 기록)
고쳐 줄 때 ─▶ records/memory.md (취향·이유, 즉시)
매주 월요일 ─▶ inbox ─노트로 정리─▶ records/notes/ (+ index.md, [[링크]])
                     └─원본 보관──▶ records/raw/ (읽기 전용)
                     └─보고────────▶ records/weekly/ ('확인 부탁' 포함)
```

| 파일 | 역할 |
|---|---|
| [`AGENTS.md`](AGENTS.md) | 모든 AI 공통 지침 (Claude는 `CLAUDE.md`가 불러옴) |
| [`records/memory.md`](records/memory.md) | 나에 대해 알게 된 것 |
| [`records/notes/index.md`](records/notes/index.md) | 노트 목차 |
| [`records/WEEKLY_REVIEW.md`](records/WEEKLY_REVIEW.md) | 주간 정리 절차 |
| [`records/PROMPT.md`](records/PROMPT.md) | 영상 요약 · 바꾼 점 · 프롬프트 A~F |
| [`scripts/records.py`](scripts/records.py) | `new` · `status` · `collect` · `archive` · `lint` |

**자료 넣기**: 문서·녹음 변환본·채팅 복사본을 `records/inbox/`에 넣으면 다음 주간 정리 때 노트로 옮겨진다.
