# bash stick/one.sh <Comp> <frame> <out.jpg>: a single still
B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
npx remotion still src/index.ts "$1" "$3" --frame="$2" --scale=0.5 --gl=swangle --image-format=jpeg --browser-executable="$B" --log=error
