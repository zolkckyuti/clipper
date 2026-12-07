"""Posting text for a clip (user rule 2026-12-06): every delivered clip gets copyable Instagram caption, TikTok caption,
YT Title and YT Description, kept in the clip cfg "post" block {ig, tt, yt_title, yt_desc} and written next to the render
as renders/<name>.post.md. Usage: python3 kreek/post_text.py kreek/clips/<name>.ae.json [...]"""
import json, sys
for f in sys.argv[1:]:
    c = json.load(open(f)); p = c.get('post') or sys.exit(f'{f}: no "post" block (ig, tt, yt_title, yt_desc)')
    # anti-spam (user 2026-12-07, flagged for spam): captions differ per platform and no YT title repeats another clip's
    if p['ig'].strip() == p['tt'].strip(): sys.exit(f"{f}: Instagram and TikTok captions are identical; write them differently")
    import glob as _g
    for g in _g.glob('kreek/clips/*.json'):
        if g == f: continue
        try: o = json.load(open(g)).get('post')
        except Exception: continue
        if o and o.get('yt_title', '').strip().lower() == p['yt_title'].strip().lower(): sys.exit(f"{f}: YT title already used by {g}")
    out = f"# {c['name']}\n\nInstagram caption:\n```\n{p['ig']}\n```\nTiktok caption:\n```\n{p['tt']}\n```\nYT Title:\n```\n{p['yt_title']}\n```\nYT Description:\n```\n{p['yt_desc']}\n```\n"
    open(f"renders/{c['name']}.post.md", 'w').write(out); print(out)
