# TECARTE — Noir Arch 릴스/쇼츠/틱톡 (9:16, 21초)

| 폴더 | 파일 | 내용 |
|---|---|---|
| final/ | TECARTE_NoirArch_EN_1080x1920.mp4 | 영문 완성본 (1080×1920, 30fps, 21.0s, 음악 포함) |
| final/ | TECARTE_NoirArch_KO_1080x1920.mp4 | 국문 완성본 (화면 텍스트만 국문, 엔딩 카드 영문) |
| clean/ | 01_build_clean_1080x1920_30fps.mp4 | 빌드 10.03s, 텍스트·로고·오디오 없음 |
| clean/ | 02_hold_clean_1080x1920_30fps.mp4 | 완성 화면 유지 2.17s (느린 줌인 포함) |
| clean/ | 03_flyin_clean_1080x1920_30fps.mp4 | 플라이인 6.00s (빌드와 겹치는 프레임 제거, 완성본과 같은 샤프닝 적용) |
| music/ | TECARTE_music_22s.mp3 | 생성 원본 22s |
| music/ | TECARTE_music_edit_21s_48k.wav | 영상에 쓴 21s 편집본 (페이드아웃, -14 LUFS 기준 정규화) |
| stills/ | TECARTE_BEFORE.png / TECARTE_AFTER.png | 정지 이미지 v2 (1520×2688, 창밖 랜드마크 제거) |
| — | CAPTIONS.md | 영문·국문 캡션 원문 + 화면 텍스트 |
| — | UPLOAD_CHECKLIST.md | 업로드 전 확인 목록 (출처 포함) |
| — | PRODUCTION_LOG.md | job ID, 크레딧, 점검 기록 |

타임라인: 0–9.83 빌드(훅 0–2.1) · 9.83–12.0 완성 화면 유지(문장) · 12.0–18.0 플라이인 · 18.0–21.0 엔딩 카드

## 참고
- 클린 클립은 편집용 소재입니다. 02(완성 화면 유지)는 1.000→1.027배로 끝나고 03(플라이인)은 1.0배로 시작하며, 완성본처럼 줌 연속·0.3초 디졸브가 적용되어 있지 않아 그대로 붙이면 12초 지점에서 배율이 살짝 튑니다. 다시 편집하실 때는 03에 같은 배율을 이어 주시거나 짧은 디졸브를 넣어 주세요.
- 손대지 않은 24fps 원본(힉스필드 1080p 출력): work/finals_src/build_1080p.mp4, work/finals_src/flyin_1080p.mp4
- 플라이인 확정본은 빌드보다 질감이 부드럽습니다(480p 드래프트 꼬리를 참조로 생성). 선택안 B에 따라 플라이인 구간에만 약한 샤프닝(ffmpeg unsharp 9×9, 휘도 1.2, 색 미적용)을 넣었습니다. 윤곽은 또렷해졌지만 부클레 같은 미세 질감은 되살아나지 않습니다. 비교: work/qa/flyin_sharpening_compare.jpg
- 샤프닝 전 원본이 필요하면 work/finals_src/flyin_1080p.mp4(24fps 원본)를 쓰세요.
