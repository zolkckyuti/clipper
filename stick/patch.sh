#!/bin/bash
# Put a re-rendered stretch into a finished part, sound untouched.
# Usage: bash stick/patch.sh part.mp4 stretch.mp4 <first frame of the stretch> out.mp4   (render the stretch with --frames=A-B --muted)
set -e
n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$2")
ffmpeg -y -v error -i "$1" -i "$2" -filter_complex "[1:v]setpts=PTS-STARTPTS+$3/30/TB[p];[0:v][p]overlay=eof_action=pass:enable='between(n,$3,$(($3+n-1)))',format=yuv420p[o]" -map '[o]' -map 0:a -c:v libx264 -crf 15 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 90000 -c:a copy -movflags +faststart "$4"
echo "patched frames $3-$(($3+n-1))"
