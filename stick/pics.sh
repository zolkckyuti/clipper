# bash stick/pics.sh <out folder> <Comp:frame> ...: chosen stills on one sheet, <out>/all.jpg
O=$1; shift; mkdir -p "$O"; rm -f "$O"/*.jpg; B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
npx remotion bundle src/index.ts --out-dir "$O/b" > "$O/b.log" 2>&1; export O B
printf "%s\n" "$@" | xargs -P "${P:-2}" -I{} bash -c 'x={}; f=$(printf %05d ${x#*:}); npx remotion still "$O/b" ${x%:*} "$O/${x%:*}_$f.jpg" --frame=${x#*:} --scale=0.334 --gl=swangle --image-format=jpeg --browser-executable="$B" --log=error --timeout=120000'
rm -rf "${O:?}/b"; montage -label '%t' "$O"/*_*.jpg -tile 4x -geometry +2+2 "$O/all.jpg"; echo "PICS $O/all.jpg"
