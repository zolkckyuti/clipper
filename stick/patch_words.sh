#!/bin/bash
# Re-render only the moments of finished parts whose captions hold a quote mark, and patch them in (after a change to the captions in film.tsx).
# Usage: bash stick/patch_words.sh <work folder> 10 02 05 ...
W=$1; shift; mkdir -p "$W"; B=$(ls /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
for p in "$@"; do cp renders/stick_speed_p$p.mp4 "$W/cur.mp4"; ok=1
  while read -r a b; do npx remotion render src/index.ts Speed$p "$W/s.mp4" --frames=$a-$b --muted --concurrency=1 --gl=swangle --browser-executable="$B" --crf=15 --color-space=bt709 --jpeg-quality=95 --log=error </dev/null && bash stick/patch.sh "$W/cur.mp4" "$W/s.mp4" $a "$W/n.mp4" </dev/null && mv "$W/n.mp4" "$W/cur.mp4" || { ok=0; break; }; done < <(python3 -c "
import json
r=[]
for l in json.load(open('src/stick/speed_p$p.json'))['lines']:
    for w,a,b in l['w']:
        if '\"' in w:
            x,y=max(0,round(a*30)-2),round(b*30)+9
            if r and x-r[-1][1]<50: r[-1][1]=y
            else: r.append([x,y])
for x in r: print(*x)")
  [ $ok = 1 ] && cp "$W/cur.mp4" renders/stick_speed_p$p.mp4 && echo "WORDS $p done" && python3 stick/glitch.py renders/stick_speed_p$p.mp4 || echo "WORDS $p FAILED"; done
