#!/usr/bin/env bash
# Build all deliverables from the conformed 1080p clips.
# usage: finalize.sh <conformed_dir>
set -euo pipefail
C="$1"
cd "$(dirname "$0")/.."            # work/
D=../deliverables
MUSIC="$D/music/TECARTE_music_22s.mp3"
mkdir -p "$D/final" "$D/clean"
python3 -I scripts/overlays.py layers >/dev/null
python3 -I scripts/compose.py "$C/build_30.mp4" "$C/flyin_30.mp4" "$MUSIC" en "$D/final/TECARTE_NoirArch_EN_1080x1920.mp4"
python3 -I scripts/compose.py "$C/build_30.mp4" "$C/flyin_30.mp4" "$MUSIC" ko "$D/final/TECARTE_NoirArch_KO_1080x1920.mp4"
# clean clips: no text, no logo, no audio
cp "$C/build_30.mp4" "$D/clean/01_build_clean_1080x1920_30fps.mp4"
python3 -I scripts/compose.py --clean "$C/build_30.mp4" "$D/clean/02_hold_clean_1080x1920_30fps.mp4"
cp "$C/flyin_30.mp4" "$D/clean/03_flyin_clean_1080x1920_30fps.mp4"
# the 21 s music edit exactly as used in the videos
ffmpeg -v error -y -i "$MUSIC" -af "atrim=0:21,asetpts=N/SR/TB,afade=t=out:st=20.5:d=0.5,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -ar 48000 -c:a pcm_s24le "$D/music/TECARTE_music_edit_21s_48k.wav"
for f in "$D"/final/*.mp4 "$D"/clean/*.mp4; do
  printf '%s: ' "$(basename "$f")"
  ffprobe -v error -count_frames -show_entries stream=codec_type,width,height,r_frame_rate,nb_read_frames:format=duration \
    -of compact=p=0:nk=1 "$f" | tr '\n' ' '; echo
done
