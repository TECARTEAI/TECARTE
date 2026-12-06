# SELF BUILDING — the gravity effect (사용자 제공 가이드) 진행 계획 — 2026-12-06

가이드 원래 구성: Nano Banana 2(이미지) + Seedance 2.5(영상), 15초, 9:16
이번 진행: **나노바나나 없이 힉스필드만** — 이미지는 GPT Image 2.6, 영상은 Seedance 2.5

## 단계
| 단계 | 가이드 | 이번 진행 | 크레딧(견적) |
|---|---|---|---|
| 0. 완공 건물 렌더 | 사용자가 가진 렌더/사진 사용 | 렌더가 없으므로 가이드의 건물 설명대로 GPT Image 2.6으로 생성(9:16) | 2 |
| 1. 부지 비우기 | Nano Banana 2 + 아래 프롬프트 | GPT Image 2.6 편집(완공 렌더 참조) + 아래 프롬프트 그대로 | 2 (재시도 시 회당 2) |
| 2. 영상 설정 | Seedance 2.5, 15초, 9:16, 1080p, 오디오 켬 / 빈 부지 = 이미지 참조(첫 프레임 아님), 완공 = 끝 이미지 | 동일 + 사용자 규칙대로 480p 드래프트 먼저 | 드래프트 45 |
| 3. 1080p 확정 | — | draft_job_id로 확정 | 240 |
| 합계 | | | **289** (잔액 305.66 → 약 16.66) |

## 0. 완공 건물 렌더 프롬프트 (가이드에 없어 새로 작성, 영상 프롬프트의 건물 묘사를 그대로 사용)
```
Photorealistic architectural render, vertical 9:16, elevated three-quarter aerial view from drone height of one tall, slender, premium residential tower with a light concrete and stone facade, refined balconies, realistic windows, subtle glass and clean vertical lines, elegant high-end residential character, the full tower visible from the street to the roofline. A calm city street with a few parked cars, a low wall and fence along the site edge, neighbouring low-rise buildings, a tree line in the distance, soft blue sky with scattered clouds and warm late-afternoon light. No signage, no text, no logos, no watermark, no hotel appearance.
```

## 1. 부지 비우기 프롬프트 (가이드 원문 그대로)
```
Edit this architectural render/image by removing the entire building and all landscaping directly associated with the property, leaving a completely empty raw construction site in the exact same location. Replace the building footprint with flat exposed dirt, compacted soil, tire marks, loose gravel, scattered rubble, timber pieces and realistic construction debris. Remove the structure, podium, terraces, planted areas, water features and any trees or vegetation that clearly belong to the development. Preserve everything outside the project area exactly as it is: identical camera position, framing, perspective and lens, the same street and parked vehicles, surrounding walls and fences, neighbouring buildings, distant landscape, tree line and background. Keep the sky completely unchanged, including the exact cloud formations, lighting direction and atmosphere. Maintain the original color grading, exposure, shadows, depth of field and overall photorealistic look. The final result should look like the same photograph taken before construction began. No text, no logos, no watermark.
```
확인: 하늘·구름·조명이 같은지, 거리·주변 건물·카메라 각도가 원본과 같은지. 다르면 다시 생성.

## 2. 영상 프롬프트 (가이드 원문 그대로, Seedance 2.5)
```
Create a 15-second ultra-dynamic continuous FPV construction sequence. GRAVITY BUILD: gravity reverses across an empty construction site and progressively assembles one tall, slender, premium residential tower with light concrete / stone facade, refined balconies, realistic windows, subtle glass, clean vertical lines, elegant high-end residential character, no signage, no text, no hotel appearance. Same architecture, same proportions, same footprint and same location throughout. Photorealistic cinematic construction blockbuster, IMAX scale, 14mm extreme wide-angle, aggressive speed ramps, realistic materials and physics, strong camera inertia, readable but intense motion blur, volumetric dust, dramatic air displacement, heavy structural impacts. One continuous impossible FPV shot, no visible cuts.

00:00-00:02 GROUND ACTIVATION: Camera races 20 cm above rough bare dirt across an empty construction lot toward the future building footprint. Ground vibrates. Small stones, dust, bolts, rebar fragments and metal pieces begin to detach and rise upward in a brief cinematic slow-motion moment. Camera pushes directly through the floating particles in close-up while dust drifts past lens.

00:02-00:04 GRAVITY REVERSAL: Slow motion snaps into full-speed chaos. Gravity violently flips. Steel beams, reinforcement cages, concrete components, columns and slabs launch upward from the ground. Foundation elements align and SNAP into place with heavy impact. Dust and gravel stream upward toward the sky. Camera surges forward into the rising materials and whips into a tight orbital path around the foundation.

00:04-00:06 FOUNDATION TO FRAME: Camera circles the forming base at high speed. Structural columns rise from below inches from the lens, rotate into vertical alignment and lock sequentially into the growing frame. Floor slabs shoot upward, rotate and slam into place. Camera stays in a tight, energetic orbit while the structure rapidly starts growing.

00:06-00:09 ORBITAL BUILD: Camera bursts into a fast close orbit around the half-built tower. The shot must stay mostly rotational around the building, not a straight vertical climb. Columns, beams and slabs continue assembling while wall sections, facade surfaces and exterior cladding begin attaching. Strong parallax, controlled chaos, close near-misses as camera slips past columns and incoming structural pieces.

00:09-00:12 FACADE STORM: Camera races inches from the exterior while the building envelope visibly completes. Facade panels, balcony modules, window frames and glass units launch upward from street level, overtake camera, rotate into exact orientation and SNAP onto the structure in synchronized waves. Camera keeps circling the building, gradually gaining height, weaving close to balconies and freshly installed facade sections. Walls, windows and balconies must be clearly seen assembling, not only the structural frame.

00:12-00:14 UPPER ORBIT / FINAL BUILD: Camera reaches the upper floors while maintaining the orbit. Final exterior wall sections, upper facade panels, window systems and balcony elements fly into place around the lens. Construction intensity increases. Remaining roof and upper structural components assemble as camera begins transitioning from the orbit into one ascending spiral.

00:14-00:15 FINAL ASCENT / HERO REVEAL: Camera performs one fast ascending spiral up the completed upper facade, passes just above the roofline and over the top of the finished building. Final roof and facade elements SLAM into their exact positions in one synchronized impact. Camera rockets slightly backward and upward into a dramatic elevated three-quarter hero reveal of the completed residential tower.

Gravity direction must remain visually obvious: first part materials and dust move UP as gravity reverses; all assembly is driven upward from the ground into place. Maximum speed, danger, scale, controlled chaos, near-misses, realistic motion blur, concrete dust, metallic reflections and volumetric light. Show structure + walls + facade + windows + balconies clearly. No static hovering, no dead middle, no repetitive straight-up path, no teleporting parts, no popping, no morphing, no duplicated floors, no inconsistent architecture, no random extra towers, no sci-fi look, no text, captions, logos or watermark.

Audio: no music and no voiceover, only cinematic construction SFX — deep rumbling as gravity flips, rushing wind, rotor whine, heavy metal impacts, concrete slams, debris whooshing past the lens, structural locking sounds, balcony and window snaps, and a massive low-end final impact with settling dust.

Format: 9:16 vertical.
```
- 이미지 역할: 빈 부지 = image_references(첫 프레임 아님), 완공 렌더 = end_image
- 견적(힉스필드, 2026-12-06): 15초 480p 드래프트 45 / 1080p 240 (오디오 켬·끔 동일)
