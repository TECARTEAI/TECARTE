# TECARTE — Gravity Build 릴스 (사용자 제공 가이드 "SELF BUILDING — the gravity effect", 힉스필드만 사용)

| 파일 | 내용 |
|---|---|
| TECARTE_GravityBuild_original_seedance_1080x1920.mp4 | 가이드 그대로의 Seedance 2.5 결과물: 1080×1920, 24fps, 15.04초, 효과음만(배경음악 제거, -20.4 LUFS) |
| TECARTE_GravityBuild_1080x1920.mp4 | 30fps 변환 + 15.03초부터 TECARTE 엔딩 카드(3.2초), 총 18.23초, 효과음만(배경음악 제거, -15.8 LUFS / TP -1.1 dBFS), 워터마크 없음 |

- 가이드와 다른 점: Nano Banana 2 대신 GPT Image 2.6(완공 렌더 생성 + 부지 비우기 편집), 건물 묘사를 TECARTE 올블랙 타워로 한 줄 변경, 480p 드래프트 확인 후 1080p 확정
- 가이드와 같은 점: Seedance 2.5, 15초, 9:16, 1080p, 오디오 켬, 빈 부지 = 참조 이미지(첫 프레임 아님), 완공 = 끝 이미지, 영상 프롬프트 나머지 원문
- 흐름: 0–3s 맨흙 위 저공 FPV·돌과 먼지 상승 → 3.5–5s 철근 기둥·슬래브 → 5–8s 빠른 궤도 조립 → 8–13s 블랙 외장·골드 라인·창 → 13.5–15s 완공 공개(끝 이미지 구도)
- 5–8s 큰 프레임 변화는 슬래브가 화면을 가로지르는 빠른 움직임(컷 아님)
- 배경음악 제거(2026-12-06 사용자 요청): Seedance가 프롬프트("no music")와 달리 음악을 섞어 생성 → 화성·타악 분리(STFT 4096/512, 시간축 0.44s 중앙값 vs 주파수축 290Hz 중앙값, 여유 1.6배)로 지속 음높이 성분만 약 22dB 감쇠. 80Hz–4kHz 음악성 에너지 비율 0.21 → 0.05. 충격음·바람·낮은 울림은 유지. 음높이가 있는 효과음(로터 휘잉 소리 등)도 일부 줄었을 수 있음. 효과음 트랙: gravity/src/gravity_sfx_only.wav
- 기록·프롬프트: gravity/README.md, deliverables/next/GRAVITY_BUILD_PLAN.md
- 크레딧: 이미지 4 + 드래프트 45 + 1080p 240 = 289 (잔액 305.66 → 16.66)

## 캡션 예시
```
Gravity, reversed. A tower in black and gold.
The Art of Space — TECARTE
#TECARTE #TheArtofSpace #architecture #luxuryresidence #selfbuilding
```
```
중력을 거슬러 올라간, 블랙 앤 골드의 타워.
The Art of Space — TECARTE
#TECARTE #테카르떼 #건축 #하이엔드레지던스 #올블랙
```

## 캡션 추천 (2026-12-06)
A안 — 절제형
```
Gravity, reversed.
Stone, steel and a single line of gold, rising into place.
The Art of Space — TECARTE
#TECARTE #TheArtofSpace #architecture #luxuryresidence #blackarchitecture
```
```
중력을 거슬러, 제자리를 찾아가는 것들.
블랙 스톤과 철골, 그리고 한 줄의 골드.
The Art of Space — TECARTE
#TECARTE #테카르떼 #건축디자인 #하이엔드레지던스 #올블랙
```
B안 — 질문형(댓글 유도)
```
From bare ground to a black tower — in fifteen seconds.
Which moment caught you: the first lift, or the last line of gold?
The Art of Space — TECARTE
```
```
맨땅에서 블랙 타워까지, 15초.
처음 떠오르는 순간과 마지막 골드 라인, 어느 쪽이 더 오래 남으셨나요?
The Art of Space — TECARTE
```
C안 — 짧은 훅형(틱톡·쇼츠)
```
Built upward. In black.
The Art of Space — TECARTE
```
```
위로 짓다. 검게.
The Art of Space — TECARTE
```
유튜브 쇼츠 제목: `Gravity Reversed — A Black Tower Builds Itself | TECARTE` / `중력을 거슬러 지어지는 블랙 타워 | TECARTE`
쓰레드: B안 + 주제 태그 1개 `TECARTE`
선택 문장(실제 사례로 오해 방지): `A concept study in black and gold.` / `블랙과 골드로 그린 공간 콘셉트입니다.`
