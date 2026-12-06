"""Pop-up image for a keyword (user rule 2026-12-06: image pop-ups on words that have a logo or need emphasis, e.g.
Google, YouTube, money): finds a high-quality image on Wikimedia Commons (free licences, originals up to 1600 px),
removes the background with rembg (isnet-general-use) unless the file already has transparency, trims it to the subject
and writes public/pops/<slug>.png. Prints the candidates so a better one can be picked with --pick N.
Usage: python3 tools/popup_img.py "<search terms>" <slug> [--pick N] [--keep-bg]
Look at the result before using it (a wrong logo or a bad cut-out reads as AI slop). Flags and other full-frame
graphics need --keep-bg (rembg removed the white half of the Indonesian flag)."""
import io, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from PIL import Image

q, slug = sys.argv[1], sys.argv[2]
pick = int(sys.argv[sys.argv.index('--pick') + 1]) if '--pick' in sys.argv else 0
keep_bg = '--keep-bg' in sys.argv
UA = {'User-Agent': 'clipper-popups/1.0 (video editing tool)'}
# "File:Exact name.svg" fetches that file; anything else is a Commons search. Retries Commons' 429 rate limit with backoff.
sel = dict(titles=q) if q.startswith('File:') else dict(generator='search', gsrsearch=f'filetype:bitmap|drawing {q}', gsrnamespace=6, gsrlimit=12)
api = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(
    action='query', format='json', prop='imageinfo', iiprop='url|size|mime|extmetadata', iiurlwidth=1600, **sel))
import time
def fetch(u):
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 5: raise
            time.sleep(15 * (k + 1))
res = json.loads(fetch(api)).get('query', {}).get('pages', {})
cands = []
for p in sorted(res.values(), key=lambda p: p.get('index', 99)):
    ii = p['imageinfo'][0]
    if ii['mime'] not in ('image/png', 'image/jpeg', 'image/svg+xml', 'image/webp'): continue
    if max(ii['width'], ii['height']) < 600 and ii['mime'] != 'image/svg+xml': continue
    lic = ii.get('extmetadata', {}).get('LicenseShortName', {}).get('value', '?')
    cands.append((p['title'], ii.get('thumburl') or ii['url'], ii['mime'], lic))
for i, c in enumerate(cands): print(i, c[0], c[2], c[3])
if not cands: sys.exit('no candidates: try other terms')
title, url, mime, lic = cands[pick]
im = Image.open(io.BytesIO(fetch(url))).convert('RGBA')
has_alpha = im.getchannel('A').getextrema()[0] < 250
if not keep_bg and not has_alpha:
    from rembg import remove, new_session
    im = remove(im, session=new_session('isnet-general-use'))
bb = im.getchannel('A').point(lambda a: 255 if a > 16 else 0).getbbox()
if bb: im = im.crop(bb)
os.makedirs('public/pops', exist_ok=True)
out = f'public/pops/{slug}.png'; im.save(out)
open('public/pops/CREDITS.txt', 'a').write(f'{slug}.png <- {title} ({lic}) {url}\n')
print('saved', out, im.size, '| from', title, '|', lic)
