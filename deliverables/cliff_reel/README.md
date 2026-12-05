# TECARTE — Noir Cliff 릴스 (참고 #4 프롬프트의 TECARTE 버전, Seedance 2.5)

| 파일 | 내용 |
|---|---|
| TECARTE_NoirCliff_1080x1920.mp4 | 1080×1920, 30fps, 14.74초, TECARTE 음악(기존 곡 재사용), -12.7 LUFS / TP -1.4 dBFS |
| TECARTE_NoirCliff_nomusic_1080x1920.mp4 | 같은 영상, 음악 없음 |
| **TECARTE_NoirCliff_slowmo_1080x1920.mp4** | 슬로모션 버전(정지 없음): 15.22초, 음악 포함, -12.8 LUFS / TP -1.4 dBFS |
| TECARTE_NoirCliff_slowmo_nomusic_1080x1920.mp4 | 슬로모션 버전, 음악 없음 |

- 0–11.25초: Seedance 2.5 1080p 확정본(드래프트 v1). 공사 부지 → 안개 속 자재 → 골드 라인 → 돌출 유리 상층 → 앰버 조명·풀·파이어피트 → 끝 이미지 구도
- 유리판 장면의 긴 멈춤(확정본 4.5–5.1s 거의 정지)을 편집에서 축소: 60fps 보간 후 4.10–5.40s를 1.8×/3.75×/1.6×로 재매핑 → 거의 정지 프레임 0, 약 0.3–0.4초 순간 감속만 남음
- 11.25–11.54초 마지막 프레임 유지 → 11.54초(음악 강박) 엔딩 카드 시작, 14.74초 종료
- 화면 문구 없음. 로고는 엔딩 카드에만(2026-12-05 상시 워터마크 제거)
- 원본(24fps, 무편집): noir_cliff/src/noir_cliff_1080p.mp4

## 슬로모션 버전 (정지 없음)
- 유리판이 다가오는 구간(원본 3.6–5.3s)을 움직임 기반 속도 곡선으로 재매핑: 움직이는 부분은 최대 0.45×로 늦추고(약 1.15초 슬로모션), 거의 정지한 원본 4.8–5.15s는 빠르게 통과 → 결과 구간 3.6–5.34s 동안 화면 움직임이 끊기지 않음(근정지 프레임 0)
- 앞뒤 0.25초는 코사인 곡선으로 속도를 부드럽게 연결, 엔딩 카드 12.02s(음악 강박 11.98s 근처) 시작
- 속도 곡선: noir_cliff/slowmo_timemap.json

## 크레딧 (이 릴스)
| 항목 | 크레딧 |
|---|---|
| 시작·끝 이미지 | 4 |
| 480p 드래프트 v1 (확정에 사용) | 36 |
| 480p 드래프트 v2 (수정 프롬프트, 미사용) | 36 |
| 1080p 확정 | 192 |
| **합계** | **268** (잔액 573.66 → 305.66) |

## 캡션 예시
```
Raised from the cliff, in black.
Stone, charred timber, dark glass — and a single line of gold.
The Art of Space — TECARTE
#TECARTE #TheArtofSpace #architecture #luxuryhomes #blackhouse
```
```
절벽 위에, 검은 집 한 채.
블랙 스톤, 탄화 목재, 다크 글라스, 그리고 한 줄의 골드.
The Art of Space — TECARTE
#TECARTE #테카르떼 #건축디자인 #하이엔드주택 #올블랙하우스
```
