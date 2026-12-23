#!/bin/bash
# Join the parts of a long video. Usage: bash stick/join.sh out.mp4 part1.mp4 part2.mp4 ...
# Picture and sound are encoded once more in one piece: a patched part has other encoder settings, and copying those side by side breaks some players.
set -e; out=$1; shift; t=$(mktemp -d); trap 'rm -rf "${t:?}"' EXIT
for f in "$@"; do [ -s "$f" ] || { echo "missing: $f"; exit 1; }; echo "file '$(realpath "$f")'" >> "$t/list"; done
ffmpeg -y -v error -f concat -safe 0 -i "$t/list" -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af aresample=async=1 -c:a aac -b:a 256k -movflags +faststart "$out"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$out"
