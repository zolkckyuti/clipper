"""Posting text for a clip (user rule 2026-12-06): every delivered clip gets copyable Instagram caption, TikTok caption,
YT Title and YT Description, kept in the clip cfg "post" block {ig, tt, yt_title, yt_desc} and written next to the render
as renders/<name>.post.md. Usage: python3 kreek/post_text.py kreek/clips/<name>.ae.json [...]"""
import json, sys
for f in sys.argv[1:]:
    c = json.load(open(f)); p = c.get('post') or sys.exit(f'{f}: no "post" block (ig, tt, yt_title, yt_desc)')
    out = f"# {c['name']}\n\nInstagram caption:\n```\n{p['ig']}\n```\nTiktok caption:\n```\n{p['tt']}\n```\nYT Title:\n```\n{p['yt_title']}\n```\nYT Description:\n```\n{p['yt_desc']}\n```\n"
    open(f"renders/{c['name']}.post.md", 'w').write(out); print(out)
