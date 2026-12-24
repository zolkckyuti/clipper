#!/bin/bash
# Put a re-rendered stretch into a finished part, sound untouched. Cuts by frame number and checks that the new pictures really are in.
# Usage: bash stick/patch.sh part.mp4 stretch.mp4 <first frame of the stretch> out.mp4   (render the stretch with --frames=A-B --muted)
set -e
cnt() { ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$1" | tr -d ','; }
n=$(cnt "$2"); N=$(cnt "$1"); A=$3; E=$((A+n)); f="setpts=N/30/TB,fps=30,format=yuv420p,setsar=1"; g=""; p=""; k=0
if [ $A -gt 0 ]; then g+="[0:v]trim=end_frame=$A,$f[a];"; p+="[a]"; k=$((k+1)); fi
g+="[1:v]$f[b];"; p+="[b]"; k=$((k+1))
if [ $E -lt $N ]; then g+="[0:v]trim=start_frame=$E,$f[c];"; p+="[c]"; k=$((k+1)); fi
ffmpeg -y -v error -i "$1" -i "$2" -filter_complex "$g${p}concat=n=$k:v=1:a=0[o]" -map '[o]' -map 0:a -c:v libx264 -crf 15 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 90000 -c:a copy -movflags +faststart "$4"
M=$(cnt "$4"); [ "$M" = "$N" ] || { echo "PATCH FAILED: $M frames, should be $N"; exit 1; }
q=$(ffmpeg -v info -i "$4" -i "$2" -filter_complex "[0:v]trim=start_frame=$A:end_frame=$E,setpts=N/30/TB[x];[1:v]setpts=N/30/TB[y];[x][y]psnr" -f null - 2>&1 | grep -oE "min:[0-9.inf]+" | tail -1 | cut -d: -f2)
awk -v q="$q" 'BEGIN{exit !(q=="inf" || q+0>30)}' || { echo "PATCH FAILED: the new pictures are not in (worst match $q dB)"; exit 1; }
echo "patched frames $A-$((E-1)), worst match $q dB"
