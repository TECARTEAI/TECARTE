#!/usr/bin/env bash
# Re-render every finished reel with the current scripts (2026-12-05: no running watermark).
# usage: rerender_all.sh <scratch_dir>   (needs conf_final/ and nc_60.mp4 from earlier conforms)
set -euo pipefail
S="$1"
cd "$(dirname "$0")/../.."          # repo root
P="python3 -I work/scripts"
D=deliverables
M="$D/music/TECARTE_music_22s.mp3"
echo "[1/5] Noir Arch EN/KO (+clean clips, music edit)"; work/scripts/finalize.sh "$S/conf_final" >/dev/null
echo "[2/5] Material Palette"; $P/compose_palette.py palette/src "$D/palette_reel/TECARTE_MaterialPalette_1080x1920.mp4" palette/music/palette_music_20s.mp3
echo "[3/5] Ceiling Fan"; $P/compose_fan.py "$D/fan_reel/TECARTE_CeilingFan_clean_noaudio_1080x1920.mp4" fan/music/fan_music_17s.mp3 "$D/fan_reel/TECARTE_CeilingFan_1080x1920.mp4"
echo "[4/5] Sketch to Space x4"
$P/compose_sketch.py sketch/v2 "$M" "$D/sketch_reel/TECARTE_SketchToSpace_1080x1920.mp4"
$P/compose_sketch.py sketch/v2 none "$D/sketch_reel/TECARTE_SketchToSpace_nomusic_1080x1920.mp4"
$P/compose_sketch.py sketch/v2 "$M" "$D/sketch_reel/TECARTE_SketchToSpace_notext_1080x1920.mp4" --no-text
$P/compose_sketch.py sketch/v2 none "$D/sketch_reel/TECARTE_SketchToSpace_notext_nomusic_1080x1920.mp4" --no-text
echo "[5/5] Noir Cliff x4"
SEG='[[4.10,4.46,1.8],[4.46,5.21,3.75],[5.21,5.40,1.6]]'
$P/compose_cliff.py "$S/nc_60.mp4" "$M" "$D/cliff_reel/TECARTE_NoirCliff_1080x1920.mp4" "$SEG" 11.54
$P/compose_cliff.py "$S/nc_60.mp4" none "$D/cliff_reel/TECARTE_NoirCliff_nomusic_1080x1920.mp4" "$SEG" 11.54
$P/compose_cliff.py "$S/nc_60.mp4" "$M" "$D/cliff_reel/TECARTE_NoirCliff_slowmo_1080x1920.mp4" noir_cliff/slowmo_timemap.json 12.02
$P/compose_cliff.py "$S/nc_60.mp4" none "$D/cliff_reel/TECARTE_NoirCliff_slowmo_nomusic_1080x1920.mp4" noir_cliff/slowmo_timemap.json 12.02
echo RERENDER_ALL_OK
