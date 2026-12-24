# bash stick/sheets.sh <out folder> <Part> [Part...]: one still per shot of each part (software WebGL), put on numbered contact sheets <out>/<Part>_<n>.jpg
set -e; O=$1; shift; mkdir -p "$O"; B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
npx remotion bundle src/index.ts --out-dir "$O/bundle" > "$O/bundle.log" 2>&1
for C in "$@"; do D="$O/$C"; mkdir -p "$D"; F=$(bash stick/shot_frames.sh "src/stick4/$C.tsx" 2>/dev/null)
  printf "%s\n" $F | xargs -P "${P:-2}" -I{} npx remotion still "$O/bundle" "$C" "$D/{}.png" --frame={} --scale=0.334 --gl=swangle --browser-executable="$B" --log=error --timeout=120000
  i=0; L=(); for f in $F; do convert "$D/$f.png" -gravity northwest -pointsize 30 -fill yellow -undercolor black -annotate 0 "$i" "$D/s$(printf %02d $i).jpg"; i=$((i+1)); done
  montage "$D"/s*.jpg -tile 4x4 -geometry +3+3 "$O/${C}_%d.jpg"; echo "SHEET $C $i shots"; done
rm -rf "${O:?}/bundle"
