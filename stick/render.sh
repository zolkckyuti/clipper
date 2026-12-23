# 3D comps: GL=--gl=swangle bash stick/render.sh ...
# bash stick/render.sh <Comp> <name>: full render and loudness pass (-14 LUFS) -> renders/<name>.mp4
set -e; B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1); mkdir -p out/stick
npx remotion render src/index.ts "$1" "out/stick/$2.mp4" --concurrency=${CONC:-3} $GL --browser-executable="$B" --crf=15 --color-space=bt709 --jpeg-quality=95 --log=error
ffmpeg -v error -y -i "out/stick/$2.mp4" -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 256k -ar 48000 -movflags +faststart "renders/$2.mp4"; echo "RENDERED $2 $(date +%T)"
