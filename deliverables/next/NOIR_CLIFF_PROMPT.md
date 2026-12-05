# 참고 #4 프롬프트 → TECARTE 버전: 안개 낀 절벽 위 올블랙 하우스 (제안, 미생성)

- 모델: Seedance 2.5 (12/4–12/6 규칙), omni_reference, 시작 이미지 = 착공 현장, 끝 이미지 = 완공 올블랙 하우스, 9:16, 오디오 없음, 480p 드래프트 → 승인 후 1080p 확정
- 원본과 달라진 점: 폭발·FPV 급가속 → 조용하고 정밀한 조립(브랜드 톤), 지중해 골든아워 → 안개 낀 어두운 저녁(블루아워), 흰 스터코 빌라 → 블랙 스톤·탄화 목재·블랙 글라스의 올블랙 하우스 + 절벽 위로 돌출된 펜트하우스형 유리 상층, 골드는 가는 라인 조명으로만

## ① 시작 이미지 (GPT Image 2.6)
```
Photorealistic aerial elevated view at dusk of a cliff-top building site high above a dark sea: excavated foundation trenches with exposed rebar, a raw dark-earth building footprint, stacked black stone blocks and bundled black steel beams on pallets, a small excavator, dark temporary fencing, low mist drifting across the cliff edge and over the water, deep blue-grey evening light with a last cold glow on the horizon, no house structure yet. Vertical 9:16 frame. No people, no text, no logos.
```

## ② 끝 이미지 (GPT Image 2.6, ①을 참조)
```
The identical elevated vantage point, the same dark misty evening, now showing a completed all-black cliff-top residence: a low black stone and charred-timber main level, and a penthouse-like upper level of black steel and floor-to-ceiling dark glass cantilevered out over the cliff edge, warm amber interior light glowing softly through the glass, thin brushed-gold light lines tracing the eaves and the pool edge, a long black infinity pool along the house reflecting the interior glow, a sunken fire-pit lounge with a low flame, black stone paving, sparse dark planting, mist rolling over the cliff and the sea. Quiet, restrained, gallery-like. No people, no text, no logos.
```

## ③ 영상 프롬프트 (Seedance 2.5, 12초)
```
Style & Format
Photorealistic architectural reveal, vertical 9:16, one unbroken continuous take with no cuts — the camera moves fluidly through every phase without a single edit point. A dark, misty evening throughout, matching both reference frames exactly: deep blue-grey dusk, low mist drifting over a cliff above a dark sea, warm amber light only from inside the house. Quiet, precise and restrained — a gallery-like mood, never chaotic.

Reference Frames
Start frame — the elevated aerial view of the excavated cliff-top site: foundation trenches with exposed rebar, stacked black stone blocks and black steel beams, a small excavator, mist over the cliff edge, no house yet.
End frame — the identical vantage point showing the completed all-black residence: black stone and charred-timber walls, a cantilevered penthouse-like glass upper level over the cliff, warm amber interior glow, thin brushed-gold light lines along the eaves and pool edge, a long black infinity pool, mist rolling over the cliff.

Duration
12 seconds, one continuous take.

Phase Breakdown (continuous take)
0.0s–1.5s — Static aerial framing of the bare site exactly as in the start frame. Mist drifts slowly across; a faint low tremor lifts fine dust from the trenches.
1.5s–3.0s — A deep, quiet pulse: black stone blocks, charred-timber battens, black steel beams and dark glass panes lift weightlessly out of the trenches into the mist. The camera glides forward and lower in a slow, smooth push toward the rising materials.
3.0s–3.2s — Micro slow-motion hold (0.2s) on a single dark glass pane turning in mid-air, catching the last cold blue light, mist frozen around it.
3.2s–6.0s — The materials circle in a slow, controlled spiral above the foundation, black against the mist. The camera arcs in a wide, steady orbit around them with soft motion blur.
6.0s–6.2s — Second micro slow-motion hold (0.2s) on a slim brushed-gold light line sliding into place along an edge.
6.2s–9.0s — The spiral closes inward: black stone walls, charred-timber cladding and dark glass walls lock into place section by section with soft, precise impacts. The cantilevered glass upper level slides out over the cliff edge. Warm amber lights come on room by room; thin brushed-gold lines trace the eaves and the pool edge.
9.0s–9.2s — Third micro slow-motion hold (0.2s) on the flat black roof slab settling into its final position as the infinity pool fills with dark, still water.
9.2s–12.0s — The camera eases back and rises to the exact framing of the end frame. Mist rolls across the cliff, the black pool mirrors the glowing interior, and everything settles into stillness. The final frame matches the end frame exactly.

No people, no text, no logos.
```

## 비용 (힉스필드 견적, 2026-12-05)
| 단계 | 크레딧 |
|---|---|
| 이미지 2장 | 4 |
| 12초 480p 드래프트 | 36 |
| 12초 1080p 확정 | 192 (10초로 줄이면 160) |
| 음악(선택) | 약 3 |

## ③-v2 수정 영상 프롬프트 (2026-12-05, 드래프트 v1 피드백 반영: 슬로모션 정지 축소, 블록이 기초선을 따라 질서 있게 쌓이도록)
```
Style & Format
Photorealistic architectural reveal, vertical 9:16, one unbroken continuous take with no cuts — the camera moves fluidly through every phase without a single edit point. A dark, misty evening throughout, matching both reference frames exactly: deep blue-grey dusk, low mist drifting over a cliff above a dark sea, warm amber light only from inside the house. Quiet, precise and restrained — a gallery-like mood, never chaotic. Motion stays continuous: any slowdown is only a split-second speed ramp, never a pause or freeze.

Reference Frames
Start frame — the elevated aerial view of the excavated cliff-top site: foundation trenches with exposed rebar, stacked black stone blocks and black steel beams, a small excavator, mist over the cliff edge, no house yet.
End frame — the identical vantage point showing the completed all-black residence: black stone and charred-timber walls, a cantilevered penthouse-like glass upper level over the cliff, warm amber interior glow, thin brushed-gold light lines along the eaves and pool edge, a long black infinity pool, mist rolling over the cliff.

Duration
12 seconds, one continuous take.

Phase Breakdown (continuous take)
0.0s–1.5s — Static aerial framing of the bare site exactly as in the start frame. Mist drifts slowly across; a faint low tremor lifts fine dust from the trenches.
1.5s–3.5s — The materials rise in an orderly, architectural sequence that follows the foundation lines: black stone blocks lift off their pallets and stack course by course along the trenches, black steel beams rise vertically into their exact column positions, charred-timber battens align in neat parallel rows. Every piece travels on a clean, deliberate path in formation — no tumbling, no scattered floating debris. The camera glides forward and lower in a slow, smooth push.
3.5s — A split-second speed ramp as a dark glass pane swings into its frame and catches the last cold blue light, then immediately back to full speed.
3.5s–6.0s — The walls grow upward in measured layers, like a building drawn floor by floor: stone courses, timber cladding rows and glass panels slot in side by side in a steady rhythm. The camera arcs in a wide, steady orbit with soft motion blur.
6.0s — A split-second speed ramp as a slim brushed-gold light line slides along an edge, then immediately back to full speed.
6.0s–9.0s — The cantilevered glass upper level assembles over the cliff edge, panel by panel, and its roof slab settles on top. Warm amber lights come on room by room; thin brushed-gold lines trace the eaves and the pool edge; the infinity pool fills with dark, still water.
9.0s–12.0s — The camera eases back and rises to the exact framing of the end frame. Mist rolls across the cliff, the black pool mirrors the glowing interior, and everything settles into stillness. The final frame matches the end frame exactly.

No people, no text, no logos.
```
- 견적: 12초 480p 드래프트 36 (quote s5Cv6paq…)
- v1 드래프트 측정: 유리판 정지 4.46–5.21s(약 0.75s 거의 정지, 감속·가속 포함 약 1.25s)

## ③-v3 최종 후보 (2026-12-05): v1 프롬프트 + 정지 표현만 '순간 감속, 멈춤·정지 없음'으로 교체 (나머지 v1 그대로)
```
Style & Format
Photorealistic architectural reveal, vertical 9:16, one unbroken continuous take with no cuts — the camera moves fluidly through every phase without a single edit point. A dark, misty evening throughout, matching both reference frames exactly: deep blue-grey dusk, low mist drifting over a cliff above a dark sea, warm amber light only from inside the house. Quiet, precise and restrained — a gallery-like mood, never chaotic.

Reference Frames
Start frame — the elevated aerial view of the excavated cliff-top site: foundation trenches with exposed rebar, stacked black stone blocks and black steel beams, a small excavator, mist over the cliff edge, no house yet.
End frame — the identical vantage point showing the completed all-black residence: black stone and charred-timber walls, a cantilevered penthouse-like glass upper level over the cliff, warm amber interior glow, thin brushed-gold light lines along the eaves and pool edge, a long black infinity pool, mist rolling over the cliff.

Duration
12 seconds, one continuous take.

Phase Breakdown (continuous take)
0.0s–1.5s — Static aerial framing of the bare site exactly as in the start frame. Mist drifts slowly across; a faint low tremor lifts fine dust from the trenches.
1.5s–3.0s — A deep, quiet pulse: black stone blocks, charred-timber battens, black steel beams and dark glass panes lift weightlessly out of the trenches into the mist. The camera glides forward and lower in a slow, smooth push toward the rising materials.
3.0s — A split-second speed ramp, never a pause or freeze, on a single dark glass pane turning in mid-air as it catches the last cold blue light: the motion slows only for an instant, then immediately returns to full speed.
3.0s–6.0s — The materials circle in a slow, controlled spiral above the foundation, black against the mist. The camera arcs in a wide, steady orbit around them with soft motion blur.
6.0s — A second split-second speed ramp, never a pause or freeze, as a slim brushed-gold light line slides into place along an edge, then immediately back to full speed.
6.0s–9.0s — The spiral closes inward: black stone walls, charred-timber cladding and dark glass walls lock into place section by section with soft, precise impacts. The cantilevered glass upper level slides out over the cliff edge. Warm amber lights come on room by room; thin brushed-gold lines trace the eaves and the pool edge.
9.0s — A third split-second speed ramp, never a pause or freeze, as the flat black roof slab settles into its final position and the infinity pool fills with dark, still water, then immediately back to full speed.
9.0s–12.0s — The camera eases back and rises to the exact framing of the end frame. Mist rolls across the cliff, the black pool mirrors the glowing interior, and everything settles into stillness. The final frame matches the end frame exactly.

No people, no text, no logos.```
