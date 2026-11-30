# TECARTE — Noir Arch 세로 영상 제작 기록

## 크레딧
- 시작 잔액: 932 (2026-11-29, balance 조회값)

| 단계 | 모델 / 설정 | job_id | 견적 | 상태 |
|---|---|---|---|---|
| BEFORE 이미지 | gpt_image_2_6, high, 2k, 9:16 | c40e7ef0-9b26-4585-aaeb-fe23f2d97751 | 2 | 대체됨(창밖 랜드마크) |
| AFTER 이미지 | gpt_image_2_6, high, 2k, 9:16, ref=BEFORE | 24d7de1c-9c56-43be-9205-26db024b969c | 2 | 대체됨(창밖 랜드마크) |
| BEFORE v2 (창밖 랜드마크 제거) | gpt_image_2_6 편집, ref=BEFORE v1 | 04aecf14-88eb-4ada-96d0-3eb0f99d1c8f | 2 | 완료 · 사용 |
| AFTER v2 (스카이라인 일치) | gpt_image_2_6 편집, ref=AFTER v1 + BEFORE v2 | 6a9f3384-0625-46f7-94a0-a31062817d01 | 2 | 완료 · 사용 |
| 음악 | elevenlabs_music_v2_5, 22s, instrumental | 7c3e8c59-01af-482d-a49a-50086782eab7 | 3.2 | 완료 |
| 빌드 드래프트 | seedance_2_5 omni_reference 10s 9:16 480p draft, start=BEFORE v2, end=AFTER v2 | aa4be171-167e-454e-9326-5fc0b3b4cab1 | 30 | 완료 (480×854, 24fps, 241프레임=10.04s) · 승인 대기 |

- 이미지 2장 생성 후 잔액: 926.25 (잔액 차이 5.75, 견적 합계 4와 1.75 차이. transactions 조회는 도구 오류로 확인하지 못함)
- 이미지 v2 2장 + 음악 후 잔액: 919.05 (차이 7.2 = 견적 2+2+3.2와 일치)
- 빌드 드래프트 후 잔액: 889.05 (차이 30 = 견적과 일치)
- 플라이인 참조 클립: 빌드 드래프트 마지막 48프레임(2.00s) → media 5dea5804-d019-4f57-bb06-88249d283002. 플라이인 드래프트 견적 18 (참조 포함)

## 파일
- stills/TECARTE_BEFORE.png (1520×2688)
- stills/TECARTE_AFTER.png (1520×2688)  ※ 둘 다 v2(랜드마크 제거). v1은 work/superseded/
- music/TECARTE_music_22s.mp3 (22.05s, 44.1kHz stereo, 128kbps)

## 음악 분석 (onset / RMS)
- 0~3s 패드 페이드인(피아노 없음), 피아노 8분음 간격 약 0.43s(≈70BPM)
- 9.1~9.3s 프레이즈 쉼 → 9.83s 재진입, 11.98s 강박, 17.97s 강박, 18.40s 마지막 화음, 19~21.5s 감쇠
- 2.0s 부근 ±0.3s 안에 강박 없음 → 훅 문장 퇴장은 명목 시점 유지 예정

## 빌드 드래프트 점검
- 첫 프레임 ≈ BEFORE v2, 마지막 프레임 ≈ AFTER v2 (구도 일치, 평균 픽셀 차 16.8 / 13.2 @480p)
- 움직임 에너지: 0.5~3s 큼(바닥·벽), 4~8.5s 중간(아치·천장·가구·커튼), 9s 이후 거의 정지(0.01~0.06)

## 메모
- 로고: 1cd14dfe-…는 403으로 열리지 않음. 사용자가 지정한 89c11a66-4d91-4eba-a563-69f0d8ea95fd(1080×1920 PNG) 사용.
  - 배경 #000000, 골드 #C8A96A, 아이보리 #F2EEE6 정확히 일치 → 색 투영 방식으로 심볼/워드마크/구분선/태그라인을 투명 레이어로 분리(복원 오차 <1).
  - 워터마크: 심볼 폭 76px(화면 폭 7%), y 1409–1512(하단 20% 경계 1536 바로 위), 불투명도 90%, 옅은 그림자.
- 서체: Cormorant Garamond Light(영문), Noto Serif KR Light(국문, Cormorant에 한글 없음).
- BEFORE/AFTER 50% 오버레이: 아치 안쪽 윤곽, 창, 천장선, 아일랜드 위치 일치 확인.
