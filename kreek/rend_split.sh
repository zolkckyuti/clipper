#!/bin/bash
# Low-disk render of one bar clip: Chrome caches every frame of a full 9:16 source on disk and fails near 10 s when little is free.
# Renders N parts (default 2) with lossless sound (a 60 fps frame is exactly 800 samples, so the joins are seamless), then joins them and masters like render_bar.sh. Usage: rend_split.sh <name> [parts]
cd /home/user/clipper; n=$1; N=${2:-2}; mkdir -p out/bar
B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
R="npx remotion render src/index.ts Bar-${n//_/-}"; O="--browser-executable=$B --log=error"
T=$(python3 -c "import json;d=json.load(open('src/bar/data/$n.json'));print(round(d['dur']*60))"); echo "frames $T"
: > out/bar/$n.txt
for ((i=0;i<N;i++)); do a=$((T*i/N)); b=$((T*(i+1)/N-1))
  $R out/bar/${n}_$i.mkv --codec=h264-mkv --audio-codec=pcm-16 --frames=$a-$b --concurrency=3 --crf=14 --color-space=bt709 --jpeg-quality=95 $O || exit 1; echo "file '${n}_$i.mkv'" >> out/bar/$n.txt; rm -rf /tmp/remotion-webpack-bundle-*; done
ffmpeg -v error -y -f concat -safe 0 -i out/bar/$n.txt -c:v libx264 -preset slow -crf 16 -profile:v high -pix_fmt yuv420p \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=disabled,aresample=48000" -c:a aac -b:a 256k -movflags +faststart -map_metadata -1 renders/${n}_1080p60.mp4 || exit 1
rm -f out/bar/${n}_*.mkv out/bar/$n.txt; python3 kreek/post_text.py kreek/clips/$n.ae.json > /dev/null; echo "RENDERED $n"
