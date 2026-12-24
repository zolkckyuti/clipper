"""Short from one part of a long video: the 16:9 picture stays whole inside 1080x1920, black bars above and below, two-line white
hook in the top bar (same look as src/bar). Usage: python3 stick/short_bars.py <part.mp4> <out.mp4> "<line 1>" "<line 2>" [emoji code]
PART="Part 1" in front adds that small plain text right under the picture."""
import base64, os, subprocess, sys, tempfile
src, out, l1, l2 = sys.argv[1:5]; emo = sys.argv[5] if len(sys.argv) > 5 else None
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
font = f'{root}/public/fonts/montserrat-var-normal.woff2'
size = min(58, int(1020 / (0.62 * max(len(l1), len(l2) + (2 if emo else 0)))))
img = f'<img src="data:image/png;base64,{b64(f"{root}/public/emoji-ios/{emo}.png")}" style="height:1.1em;vertical-align:-0.2em;margin-left:.15em">' if emo else ''
part = os.environ.get('PART', '')
html = f'''<style>@font-face{{font-family:M;src:url(data:font/woff2;base64,{b64(font)});font-weight:100 900}}*{{margin:0}}
div{{position:absolute;left:0;width:1080px;bottom:1292px;text-align:center;color:#fff;font:800 {size}px/1.22 M;white-space:nowrap}}
.p{{bottom:auto;top:1290px;font-size:46px;font-weight:700}}</style><div>{l1}<br>{l2}{img}</div><div class="p">{part}</div>'''
with tempfile.TemporaryDirectory() as d:
    open(f'{d}/h.html', 'w').write(html)
    js = "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2],omitBackground:true});await b.close()})()"
    subprocess.run(['node', '-e', js, f'{d}/h.html', f'{d}/h.png'], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-i', f'{d}/h.png', '-filter_complex',
        '[0:v]scale=1080:608:flags=lanczos,setsar=1,pad=1080:1920:0:656:black[v];[v][1:v]overlay=0:0,format=yuv420p[o]', '-map', '[o]', '-map', '0:a',
        '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-c:a', 'copy', '-movflags', '+faststart', out], check=True)
print(out)
