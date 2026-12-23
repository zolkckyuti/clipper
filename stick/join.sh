#!/bin/bash
# Join the parts of a long video. Usage: bash stick/join.sh out.mp4 part1.mp4 part2.mp4 ...
# CRF=20 keeps 9 minutes under the 400 MB limit for sending files (18 gave 436 MB).
# Every part is decoded, set to 30 fps on one clock and encoded once in one piece. (Joining by file list stretched the picture to 51 minutes
# when one part had another time base.) Stops with an error if the length of picture, sound and the sum of the parts do not agree.
set -e; out=$1; shift; in=(); fc=; n=0; sum=0
for f in "$@"; do [ -s "$f" ] || { echo "missing: $f"; exit 1; }; in+=(-i "$f"); fc+="[$n:v]fps=30,settb=1/30,setsar=1,format=yuv420p[v$n];[$n:a]aresample=48000[a$n];"; l+="[v$n][a$n]"; n=$((n+1))
  sum=$(python3 -c "print($sum+$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"))"); done
ffmpeg -y -v error "${in[@]}" -filter_complex "$fc${l}concat=n=$n:v=1:a=1[v][a]" -map '[v]' -map '[a]' -c:v libx264 -crf ${CRF:-20} -preset fast -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart "$out"
python3 - "$out" "$sum" <<'P'
import subprocess, sys
d = [float(x) for x in subprocess.run(['ffprobe','-v','error','-show_entries','stream=duration','-of','csv=p=0',sys.argv[1]],capture_output=True,text=True).stdout.split()]
print('picture and sound', d, 'parts', round(float(sys.argv[2]), 2)); sys.exit(any(abs(x - float(sys.argv[2])) > 1 for x in d) and 'LENGTH WRONG')
P
