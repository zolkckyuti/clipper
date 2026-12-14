---
tags: [project, campaign, cube, atomic-heart, clipfarm]
date: 2026-12-14
---
# Atomic Heart: The CUBE – Trailer Reaction (Clip Farm, Content Rewards)

Back to [[START HERE]] · style: [[Bar style]]

- **Campaign:** contentrewards.com/c/campaigns/d3f04fab-…
  - **Pay:** $2 per 1K views; min $2.50, max $350 per clip.
  - **Platforms:** TikTok, IG Reels, YT Shorts.
  - **Brief:** Google Doc "ClipFarm x Atomic Heart: The Cube, Wave 1".
- **Rules:**
  - **Footage:** ONLY the provided footage, from Dropbox "Wave 1". Outside clips are rejected, and so are split-screen edits.
  - **Captions and tags:** tag no one. Captions are written by the clipper, in English, with no ad words (wishlist, buy, link in bio).
    #TheCube is optional; never #ad or #sponsored.
  - **Audio:** the clip's own sound or the app's sounds only, so no added music.
  - **Posting:** Dec 10–17. Posts stay up 30 days with likes visible.
  - **Audience and pages:** 0.5 %+ engagement, 40 %+ of views from US/UK/CA/AU. Gaming pages only; meme or entertainment pages
    only if they already post gaming content.
  - **Not allowed:** fake leaks or features, NSFW content, bait posts.
  - **Streamer reactions:** positive ones only.
- **Footage:**
  - **Dropbox:** the folder zip is 4.68 GB. The server ignores byte ranges, and the zip uses data descriptors, so stream_unzip fails.
    The workaround is a stream splitter (scratchpad `zsplit.py`) that walks the local headers and finds each entry's end by the
    "data descriptor + next header" signature, then saves only the matching names.
  - **Contents:**
    - MAIN TRAILER: a vertical 150 s cut with a blurred fill.
    - SUPPLEMENTARY TRAILER: "The CUBE - Announcement Trailer", 4K 16:9, 90 s. We used this one.
    - TEASERS: 5 clips.
    - STATICS: key art.
    - STREAMER REACTIONS: about 16 broadcasts (xQc, Ludwig, Emiru, …). xQc's and Ludwig's are lukewarm or negative ("goon slop"),
      so they were not used.
- **Clips (2026-12-14), built with `kreek/cube_build.py`** (square crops of the 4K source; audio ranges listed separately from the shots):
  - **cube_reveal:** "it's in the sky, a giant cube… what if it was always there…", with L-cuts over cube and world shots.
  - **cube_monsters:** 23 fast monster and fight shots over trailer audio 52–70.5.
