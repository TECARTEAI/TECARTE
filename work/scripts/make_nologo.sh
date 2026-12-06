#!/usr/bin/env bash
# Cut every finished reel just before its ending logo card (no watermark already), 0.6 s audio fade.
set -euo pipefail
cd "$(dirname "$0")/../.."
D=deliverables; O=$D/nologo
cut() { # in out t_end
  local fade=$(python3 -c "print(max($3-0.6,0))")
  ffmpeg -v error -y -i "$1" -t "$3" -af "afade=t=out:st=$fade:d=0.6" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p \
    -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$2"
  printf '%s %ss\n' "$(basename "$2")" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$2")"
}
cut "$D/final/TECARTE_NoirArch_EN_1080x1920.mp4" "$O/TECARTE_NoirArch_EN_nologo.mp4" 18.0
cut "$D/final/TECARTE_NoirArch_KO_1080x1920.mp4" "$O/TECARTE_NoirArch_KO_nologo.mp4" 18.0
cut "$D/palette_reel/TECARTE_MaterialPalette_1080x1920.mp4" "$O/TECARTE_MaterialPalette_nologo.mp4" 16.0
cut "$D/fan_reel/TECARTE_CeilingFan_1080x1920.mp4" "$O/TECARTE_CeilingFan_nologo.mp4" 12.0
for v in "" _nomusic _notext _notext_nomusic; do
  cut "$D/sketch_reel/TECARTE_SketchToSpace${v}_1080x1920.mp4" "$O/TECARTE_SketchToSpace${v}_nologo.mp4" 16.68
done
for v in "" _nomusic; do cut "$D/cliff_reel/TECARTE_NoirCliff${v}_1080x1920.mp4" "$O/TECARTE_NoirCliff${v}_nologo.mp4" 11.54; done
for v in "" _nomusic; do cut "$D/cliff_reel/TECARTE_NoirCliff_slowmo${v}_1080x1920.mp4" "$O/TECARTE_NoirCliff_slowmo${v}_nologo.mp4" 12.02; done
cut "$D/gravity_reel/TECARTE_GravityBuild_1080x1920.mp4" "$O/TECARTE_GravityBuild_nologo.mp4" 15.03
echo NOLOGO_OK
