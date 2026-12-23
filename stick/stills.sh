# bash stick/stills.sh <Comp> <new output folder> <frame...>: stills three at a time and a contact sheet. Use a new folder per run.
set -e; C=$1; O=$2; shift 2; mkdir -p "$O"
export B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1) C O
npx remotion bundle src/index.ts --out-dir "$O/bundle" > "$O/bundle.log" 2>&1
printf "%s\n" "$@" | xargs -P 3 -I{} sh -c 'npx remotion still "$O/bundle" $C "$O/$(printf %05d {}).png" --frame={} --scale=0.5 --browser-executable=$B --log=error'
ffmpeg -v error -y -pattern_type glob -i "$O/*.png" -vf "tile=3x$(( ($#+2)/3 ))" -frames:v 1 "$O/sheet.jpg"
