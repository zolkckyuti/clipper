# bash stick/stills_gl.sh <Comp> <new output folder> <frame...>: stills for 3D comps (software WebGL), one browser at a time, bundle once.
set -e; C=$1; O=$2; shift 2; mkdir -p "$O"; B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
npx remotion bundle src/index.ts --out-dir "$O/bundle" > "$O/bundle.log" 2>&1
printf "%s\n" "$@" | xargs -P 2 -I{} npx remotion still "$O/bundle" "$C" "$O/{}.png" --frame={} --scale=0.5 --gl=swangle --browser-executable="$B" --log=error --timeout=120000
rm -rf "${O:?}/bundle"  # the bundle holds a copy of public/ (about 1 GB), so it goes once the stills exist
