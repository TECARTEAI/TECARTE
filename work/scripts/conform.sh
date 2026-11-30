#!/usr/bin/env bash
# Conform generated clips to 1080x1920 @ 30 fps (motion-interpolated from 24 fps).
# usage: conform.sh <build_src.mp4> <flyin_src.mp4> <out_dir>
#  - build: full clip, interpolated to 30 fps
#  - fly-in: first source frame dropped (it repeats the build's last frame),
#            last frame padded so interpolation yields a full 6.0 s = 180 frames
set -euo pipefail
B="$1"; F="$2"; O="$3"; mkdir -p "$O"
MI="minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
SC="scale=1080:1920:flags=lanczos,setsar=1"
ENC=(-c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -an)

ffmpeg -v error -y -i "$B" -vf "tpad=stop_mode=clone:stop=2,$MI,$SC,trim=end_frame=301,setpts=N/30/TB" "${ENC[@]}" "$O/build_30.mp4"
ffmpeg -v error -y -i "$F" -vf "select='gte(n\,1)',setpts=N/24/TB,tpad=stop_mode=clone:stop=4,$MI,$SC,trim=end_frame=180,setpts=N/30/TB" "${ENC[@]}" "$O/flyin_30.mp4"
for f in build_30 flyin_30; do
  printf '%s: ' "$f"; ffprobe -v error -count_frames -show_entries stream=width,height,r_frame_rate,nb_read_frames -of csv=p=0 "$O/$f.mp4"
done
