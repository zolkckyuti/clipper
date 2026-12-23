#!/bin/bash
# Join the parts of a long video. Usage: bash stick/join.sh out.mp4 part1.mp4 part2.mp4 ...
# The picture is copied untouched; the sound is encoded once more in one piece, so there are no clicks at the joins.
set -e; out=$1; shift; t=$(mktemp -d); trap 'rm -rf "${t:?}"' EXIT
for f in "$@"; do [ -s "$f" ] || { echo "missing: $f"; exit 1; }; echo "file '$(realpath "$f")'" >> "$t/list"; done
ffmpeg -y -v error -f concat -safe 0 -i "$t/list" -c:v copy -af aresample=async=1 -c:a aac -b:a 256k -movflags +faststart "$out"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$out"
