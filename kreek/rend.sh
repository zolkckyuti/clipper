#!/bin/bash
# render each named clip (retry up to 3x), then write its posting text
cd /home/user/clipper
for n in "$@"; do
  ok=0; for k in 1 2 3; do bash kreek/render_bar.sh $n 2>&1 | tr -c '[:print:]\n' '?' | tee -a .work/rend_$n.log | grep -a -q "DONE $n" && { ok=1; break; }; done
  [ $ok = 1 ] && { python3 kreek/post_text.py kreek/clips/$n.ae.json > /dev/null; echo "RENDERED $n $(ffprobe -v error -show_entries format=duration -of csv=p=0 renders/${n}_1080p60.mp4) $(date +%T)"; } || echo "RENDER FAIL $n"
done
