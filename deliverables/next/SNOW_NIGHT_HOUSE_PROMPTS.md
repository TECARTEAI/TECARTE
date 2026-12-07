# 눈 내리는 밤의 블랙 모던하우스 — 외부 풍경 + 실내 공간 세트 (2026-12-06)

## 사용자가 보여준 참고 게시물에서 파악한 것
- 형식: 캐러셀 10장(3:4), 음악 붙임, "AI 콘텐츠" 표시
- 구성: **실내 거실(첫 장 훅) → 거실 반대편 → 복층 서재 → 침실 → 주방 → 식탁 → 욕실 → 마지막 장 외관(유리벽 너머로 앞의 실내가 그대로 보임)**
- 일관성: 모든 장이 **같은 집**. 창밖 풍경(눈 덮인 소나무 숲, 멀리 작은 불빛), 자재, 조명이 같음
- 분위기: 밤, 눈 내림, 창밖은 차가운 파랑 / 실내는 따뜻한 주황 조명·촛불·벽난로 → 대비로 아늑함
- TECARTE로 바꿀 점: 나무·갈색 위주 → **블랙(외장·벽·벽난로) + 아이보리(패브릭) + 샴페인 골드(조명·수전)**, 따뜻함은 짙은 오크 천장·바닥과 촛불로

## 하우스 바이블 (모든 프롬프트 끝에 똑같이 붙임 → 같은 집으로 보이게)
```
Setting: a secluded black modern house deep in a snow-covered pine forest at night during gentle snowfall. Architecture: a tall, simple gabled volume clad in black charred timber with a black standing-seam metal roof, and a full-height glass gable wall in slim matte-black steel frames. Interior design language: quiet luxury in black, warm ivory and brushed champagne gold - black fluted wall panels, a black honed-stone linear fireplace, smoked dark oak floors, a dark smoked oak ceiling with slim black steel beams, ivory boucle and cream linen upholstery, chunky cream knit throws, brushed-gold pendants and fixtures, travertine accents, candles in glass holders, a few dried branches. Outside every window: tall snow-laden pine trees, softly falling snowflakes, a deep blue night sky, and far away on the forested slope two or three tiny warm lights. Lighting: low, warm, cozy amber glow from table lamps, candles and the fireplace, contrasting with the cool blue snow outside. Photorealistic architectural photography, vertical 9:16, full-frame camera, high dynamic range, rich deep blacks with visible texture, calm and serene. Keep the main subject in the central area of the frame so it can be cropped to 3:4 and 4:5. No people, no text, no logos, no watermark.
```

## 장면별 프롬프트 (각 장면 문장 + 위 하우스 바이블)
2~7번은 1번 결과를 참조 이미지로 넣어 자재·창밖을 맞춤.

### 1. LIVING — 거실 (첫 장, 텍스트로 생성)
```
A double-height living room facing the full-height glass gable wall, which fills most of the frame and looks out onto the snowy pine forest at night. A low, deep ivory boucle sectional sofa with cream cushions and a chunky knit throw faces the glass; a low black stone coffee table with three glowing candles, a stack of art books and a small brushed-gold bowl; a soft ivory wool rug. On the left wall, a black honed-stone linear fireplace with a calm, low flame. A brushed-gold floor lamp with a linen shade glows warm beside the sofa. At the back of the room, a mezzanine with a glass balustrade and a wall of dark bookshelves. Camera: eye level, 24mm lens, slightly to one side, looking toward the glass wall.
```

### 2. MEZZANINE — 복층 서재 (참조: 1번)
```
Same house and same materials as the reference image. The mezzanine reading nook above the living room: a wall of dark smoked oak bookshelves with softly lit shelves, a small black oak writing desk with a brushed-gold desk lamp and a candle, an ivory boucle lounge chair with a knit throw, and a glass balustrade overlooking the living room below with its ivory sofa and glowing candles, the full-height glass gable wall and the snowy forest beyond. The sloped dark oak ceiling with black steel beams above. Camera: eye level from the mezzanine, 24mm lens.
```

### 3. DINING — 식탁 (참조: 1번)
```
Same house and same materials as the reference image. A dining corner beside a floor-to-ceiling black-framed window with the snowy pine forest outside. A solid black oak dining table set for two with ivory stoneware, linen napkins and glasses, a single glowing candle, a ceramic teapot and a vase of dried golden branches; four ivory boucle dining chairs; a large brushed-gold drum pendant glowing warm low above the table. Black fluted cabinetry with a travertine countertop on one side. Camera: eye level at the end of the table, 35mm lens, symmetrical.
```

### 4. KITCHEN — 주방 (참조: 1번)
```
Same house and same materials as the reference image. The kitchen: tall black fluted cabinetry, a long black marble island with a honed edge, two brushed-gold dome pendants, a brushed-gold faucet, a warm under-cabinet light strip, a steaming ceramic mug and a brass kettle on the counter, a few winter pine sprigs in a stone vase, two dark oak counter stools. Through an opening on the right, a glimpse of the living room with its ivory sofa, candles and the glass wall onto the snowy forest. Camera: eye level, 28mm lens.
```

### 5. BEDROOM — 침실 (참조: 1번)
```
Same house and same materials as the reference image. The main bedroom under the sloped dark oak ceiling with black steel beams: a low, wide bed with ivory linen bedding, cream pillows and a chunky knit throw, black oak bedside tables with brushed-gold lamps with linen shades and a small candle, a soft ivory rug, a black fluted wall behind the bed. A tall triangular floor-to-ceiling glass gable window on one side frames the snow-laden pines and falling snow. Camera: eye level from the doorway, 24mm lens.
```

### 6. BATH — 욕실 (참조: 1번)
```
Same house and same materials as the reference image. The bathroom: a freestanding ivory stone bathtub in front of a large floor-to-ceiling black-framed window onto the snowy pine forest, a brushed-gold floor-mounted tub filler, a small dark oak stool with folded ivory towels and a glowing candle, honed black stone walls and floor, a floating dark oak vanity with an ivory stone basin, an arched mirror with a warm backlight, brushed-gold wall sconces. Camera: eye level from the doorway, 24mm lens.
```

### 7. EXTERIOR — 외관 (마지막 장, 참조: 1번)
```
The same house seen from outside at night during gentle snowfall, matching the reference interior exactly: a tall gabled volume clad in black charred timber with a snow-covered black standing-seam metal roof and a full-height glass gable wall in slim black steel frames. Through the glass, the warm double-height living room is clearly visible - the ivory sofa, the black stone linear fireplace with its flame, the glowing candles and the mezzanine with bookshelves. A low glass-walled wing extends to one side. Deep fresh snow on the ground, snow-covered stone steps up to a black front door with a warm wall lantern, snow-laden pine trees framing the house, a deep blue night sky, softly falling snowflakes, two or three tiny warm lights far away on the forested slope. Camera: eye level, three-quarter view, 28mm lens.
```

## 크레딧 (GPT Image 2.6, 9:16, 2026-12-06 견적)
| 설정 | 장당 | 잔액 6.66으로 |
|---|---|---|
| high · 2k (지금까지 쓴 설정, 1520×2688) | 2 | 3장 |
| medium · 2k | 1.75 | 3장 |
| high · 1k | 1.25 | 5장 |
| medium · 1k | 1 | 6장 |
- 1k 해상도는 2k의 절반 정도로 추정(약 760×1344) → 릴스 1080×1920에 맞추려면 확대해야 해 덜 선명할 수 있음(추정, 1장 만들어 확인 필요)
- 7장 전부 high·2k = 14 → 약 7.34 충전 필요

## 릴스 편집안 (9:16, 크레딧 0)
- 순서: 1 거실(훅) → 2 서재 → 3 식탁 → 4 주방 → 5 침실 → 6 욕실 → 7 외관(공개) → 엔딩 카드(로고는 여기에만)
- 장당 약 2초, 천천히 다가가는 줌, 짧은 디졸브. 외관 장면에만 눈 내리는 효과를 편집으로 추가 가능
- 음악: 기존 트랙은 겨울 분위기와 맞지 않음 → 음악 없는 버전을 만들고 업로드할 때 앱에서 겨울 음악 추가 권장. 새 음악 생성은 약 3.2크레딧이라 잔액상 어려움
- 같은 사진을 3:4로 잘라 캐러셀로도 사용(참고 게시물과 같은 비율)

## 생성 기록 (2026-12-07, B안: high · 1k, 장당 1.25)
| 장 | job_id | 결과 |
|---|---|---|
| 1 거실 | 7ccbf13c-6753-40bc-8c84-2ea76d91c0ad | 752×1344. 통유리 박공·블랙 벽난로·아이보리 소파·골드 펜던트·복층 서재 |
| 2 식탁 | 546fe2a6-5316-4b25-a6bb-27ce3256b055 | 1번 참조 |
| 3 침실 | fefdf503-5544-4082-92b6-b1a27077e75c | 1번 참조 (벽난로도 함께 나옴) |
| 4 욕실 | 0886cbd3-c99f-4cf3-ae47-7f2e4b2f68fe | 1번 참조 |
| 5 외관 | c743a6f6-b197-400b-b5f1-4901575e5da1 | 유리 너머로 1번 거실이 그대로 보임 |
- 잔액 6.66 → 0.41 (5 × 1.25 = 6.25, 견적과 일치)
- 2·3·6·7번(서재·주방 등)은 이번에 만들지 않음
- 결과물: deliverables/snow_reel/
