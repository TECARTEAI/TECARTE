# 참고 영상 13개 검토 — 다음 방향 추천 (2026-12-01)

- 원본 화면녹화는 이 저장소·힉스필드에 올리지 않았습니다(다른 계정 이름·UI가 보임). 분석용 프레임은 임시 폴더에만 있습니다.
- 따라 하는 것은 **형식(구성·타이밍·전환·카메라)** 뿐이며, 다른 계정의 디자인·문구·로고·음악은 쓰지 않습니다.
- 크레딧은 이번 세션 실제 견적 기준 **추정치**입니다: gpt_image_2_6 high 2k 장당 2 / seedance 480p 드래프트 초당 3, 1080p 초당 16 / 음악 약 3.

## 13개 한 줄 평가
| # | 녹화 시각 | 내용 | 따라 하기 | 판단 |
|---|---|---|---|---|
| 1 | 11-30 17:03:53 | 일러스트 스케치 "Before…" → 실사 "After" 2컷(카메라 이동) → 검정 로고 카드 | 높음 (확인) | **추천 3** |
| 2 | 11-30 17:07:01 | 욕실 설비 2026(낡음) ↔ 2027(새것) 연도 라벨, 약 1초 하드컷 | 높음 (정지컷) | 보류 — 낡은 설비 톤이 갤러리형과 안 맞음 |
| 3 | 12-01 19:48:50 | 골조 → 대형 거실 완성(고정 카메라) | 높음 | 제외 — 지금 영상과 같은 방향 |
| 4 | 11-30 16:45:15 | 착공 현장 → 큐브 폭발 → 해안 빌라, "PROMPT" 패널 | 중간 | 제외 — 같은 방향 + 프롬프트 공유형(브랜드 문구 규칙과 충돌) |
| 5 | 11-30 16:43:31 | 소재 팔레트 카드(3단 띠+세리프 라벨) → 그 소재로 만든 방, 2초 간격 | **매우 높음 (확인)** | **추천 1** |
| 6 | 11-30 16:42:49 | "TEXTURED GLASS" 소재 스포트라이트, 빠른 컷·카메라 이동 | 중간 (컷 타이밍 미측정) | 보류 — 여러 동영상 클립 필요 |
| 7 | 11-30 16:42:12 | 펼친 카탈로그에서 가구가 입체로 솟아오름 | 낮음~중간 | 제외 — 컷마다 영상 생성(비쌈), 페이지 글자 유지 어려움 |
| 8 | 11-30 16:40:30 | 천장 선풍기 날개 아래 내려다본 거실, 날개가 지날 때마다 배치가 바뀜 | 높을 것으로 추정 (미검증) | **추천 2** |
| 9 | 11-30 16:40:03 | 노트북 화면 속 주택 시공 단계 + 챕터 제목 | 중간 | 제외 — 도구 홍보형("Claude + Higgsfield"), 같은 방향 |
| 10 | 11-30 16:32:58 | 3D 모델(스케치업 느낌) → 실사 렌더, 2.93초 컷 1번 | 매우 높음 | 보너스 — 6.9초로 짧음, "콘셉트"로 표기 필요 |
| 11 | 11-30 16:35:30 | "Welcome to my home" 빌라 투어, 필기체 문구 | 중간 | 제외 — 이동 컷 다수, "my home"이 실제 집처럼 읽힘 |
| 12 | 11-30 16:36:13 | /drone-build: 공터 → 골조 → 내부 드론 → 완공 타워 | 중간 | 제외 — 같은 방향 + "Comment PROMPT" 형식 |
| 13 | 11-30 16:36:43 | /interior-build: 빈 방 → 바닥·벽·가구 → 완성 | 높음 | 제외 — 지금 영상과 같은 방향 |

확인한 근거: #5 컷 1.77/3.77/5.77/7.73/9.77/11.67/13.7초(2초 간격), 팔레트 컷 안에서만 느린 줌, 방 컷은 정지(프레임 차 0.22). #8 날개 밖 영역 변화 프레임당 최대 0.1% → 방은 정지 이미지, 날개가 덮는 동안만 교체(와이프). #1 스케치 컷 정지(0.02), After 2컷은 카메라 이동(첫·끝 프레임 차 29).
`/interior-build`, `/drone-build`는 힉스필드 전용 프리셋으로 확인되지 않았습니다(일반 생성으로 처리). #4 화면의 프롬프트는 "같은 시점의 착공 사진·완공 사진 2장을 시작/끝 프레임으로, 컷 없는 한 테이크 카메라 무브" 구조 — 이번에 만든 빌드 영상과 같은 방식입니다.

---

## 추천 1 — 소재 팔레트 → 공간 (#5 형식)
정지 이미지 + 하드컷이라 원본 리듬을 그대로 재현할 수 있고, TECARTE의 "소재로 말하는" 톤과 가장 잘 맞습니다. **영상 생성이 필요 없습니다.**

### 타임라인 (1080×1920, 30fps, 약 19초)
| 구간 | 화면 |
|---|---|
| 0–2s | 팔레트 1: ONYX / WALNUT / BRUSHED GOLD (느린 줌 1.00→1.03) |
| 2–4s | 공간 1: 누아르 아치 거실 (이번 AFTER 재사용 가능, 정지) |
| 4–6s | 팔레트 2: TRAVERTINE / SMOKED OAK / BRASS |
| 6–8s | 공간 2: 다이닝 |
| 8–10s | 팔레트 3: NERO MARQUINA / CHARCOAL / CHAMPAGNE GOLD |
| 10–12s | 공간 3: 파우더룸 |
| 12–14s | 팔레트 4: IVORY BOUCLÉ / WALNUT / BRONZE |
| 14–16s | 공간 4: 침실 |
| 16–19s | 엔딩 카드 (지금과 동일) |

### 브랜드 규칙에 맞춘 조정 (확인 필요)
- 원본은 라벨 3개가 띠마다 하나씩, 맨 아래 라벨이 화면 하단 20% 안에 있습니다. → **세 번째 라벨을 아래 띠의 윗부분(화면 높이 약 72%)으로 올려** 캡션·버튼 영역을 피합니다.
- 라벨은 문장이 아닌 소재 이름(단어)이라 "한 화면 한 문장" 규칙의 예외로 볼지 결정이 필요합니다.
- 라벨: Cormorant Garamond Light, 넓은 자간 대문자, 아이보리 또는 골드.
- 컷이 2초마다 오므로 음악은 60BPM(2박마다 컷)으로 맞춥니다.

### 프롬프트
팔레트 카드 (gpt_image_2_6, high, 2k, 9:16 — 글자는 넣지 않고 편집에서 라벨을 올림)
```
Flat, front-on, evenly lit studio photograph of three real material samples arranged as three equal full-width horizontal bands filling a vertical frame edge to edge, no gaps, no borders: top band {A}; middle band {B}; bottom band {C}. Crisp, true-to-life texture, soft diffuse light, no shadows, no objects, no text, no logos.
```
| 세트 | {A} | {B} | {C} |
|---|---|---|---|
| 1 | polished black onyx marble with soft white veining | dark walnut wood with fine straight grain | brushed gold metal with fine linear brushing |
| 2 | honed ivory travertine with natural pores | smoked oak wood, matte | satin brass metal |
| 3 | polished Nero Marquina black marble with crisp white veins | charcoal lime plaster, softly mottled | champagne gold metal, satin finish |
| 4 | ivory boucle fabric, close weave | dark walnut wood with fine straight grain | dark bronze metal, softly worn |

공간 (팔레트 카드를 image_references로)
```
Photorealistic vertical interior photograph, eye-level and perfectly symmetrical, of a quiet, gallery-like {ROOM} made only from the three materials shown in the reference image. {DETAIL}. Soft evening light, generous negative space, high-end and restrained. Keep the upper fifth of the frame as calm ceiling. No people, no text.
```
| 세트 | {ROOM} | {DETAIL} |
|---|---|---|
| 1 | (이번 AFTER 재사용) | — |
| 2 | dining room | a long smoked-oak dining table on a honed travertine floor, a travertine feature wall, a slim satin-brass linear pendant above the table |
| 3 | powder room | a floating Nero Marquina marble vanity, charcoal plaster walls, a round champagne-gold framed mirror and wall-mounted champagne-gold faucet, a thin warm light line under the vanity |
| 4 | bedroom | a low ivory boucle upholstered bed, a full-height walnut panelled wall behind it, two dark bronze wall lamps, a walnut bench at the foot of the bed |

음악 (elevenlabs_music_v2_5, 연주곡, 약 20초)
```
Minimal, elegant instrumental: solo piano over soft ambient pads at 60 BPM, a gentle piano accent every 2 seconds, calm and spacious, a soft final chord at 16 seconds, then a calm 3-second tail. No vocals, no drums.
```

### 예상 크레딧 (추정)
팔레트 4장 8 + 공간 3장 6 + 음악 약 3 = **약 17** (공간 1도 새로 만들면 약 19). 라벨·줌·컷·엔딩은 편집에서 처리(0).

---

## 추천 2 — 천장 선풍기 와이프 (#8 형식)
방은 정지 이미지이고 날개가 덮는 순간에만 바뀌는 구조로 측정되어, **날개 회전을 편집에서 합성**하면 재현 가능할 것으로 봅니다(미검증).
- 구성: 위에서 내려다본 거실 4~5가지 배치(약 2.8초씩) + 월넛 날개·브러시드 골드 허브 선풍기(투명 배경 PNG 1장)를 화면 위쪽 중심으로 회전, 모션 블러·그림자 합성.
- 위험: 날개의 모션 블러·빛이 실제처럼 보이는지. → **먼저 소규모 시험**(선풍기 1장 + 방 2장, 약 6크레딧)으로 전환 1번을 합성해 보여 드린 뒤 진행.
- 예상(추정): 전체 약 10 + 음악 약 3.

## 추천 3 — 스케치 → 실사 → 로고 (#1 형식)
엔딩이 TECARTE 로고 카드와 같은 구조라 브랜드에 잘 맞지만, After 2컷이 실제 카메라 이동이라 영상 생성이 필요합니다.
- 구성: 0–4.2s 스케치 정지("Before…") → 4.2–9.3s 실사 컷 1(이동) → 9.3–14.4s 실사 컷 2(이동) → 14.4–17.6s 로고 카드.
- 이번 교훈: 이동 컷은 **start_image로 고정한 클립**으로 만들기(드래프트 꼬리를 참조한 확장은 1080p에서 흐려짐).
- 예상(추정): 이미지 2~3장 약 6 + 5초 클립 2개(드래프트 15 + 1080p 80 각) 약 190 = **약 195**.
