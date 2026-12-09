---
tags: [project, ohnepixel, caedrel, fortnite, twitch]
date: 2026-12-07
---
# Ohnepixel GAMING campaign (Reach, Content Rewards / Whop)

Back to [[START HERE]] · style: [[Bar style]] + [[deagzzz text styles]]

## Brief (reachclipping.com/Ohnepixel, read 2026-12-07)
- **Footage:** only OhnePixel or Caedrel's new Fortnite Chapter co-stream on Dec 7. Stream footage only, start to finish.
  The hook and the whole clip come from the stream: no unrelated hook, no filler footage, no older streams, no other creators.
- **Focus:** Ohnepixel or Caedrel with the new chapter as the main focus. What to look for:
  - first reactions (map, weapons, mechanics);
  - big plays (wins, clutches, eliminations);
  - funny banter between the two.
- **Captions:** must use **#Fortnite** plus **#OhnePixel** and/or **#Caedrel** (tag both when both are in the clip).
- **Not allowed:**
  - logos of any kind;
  - showing either creator or Fortnite in a negative light;
  - hate farming, rage bait or drama framing;
  - view manipulation;
  - AI-generated content.
- **Posting:** TikTok, IG Reels, YT Shorts and X only. Submit within 30 minutes of posting.
- **Pay:** $1 per 1K views, minimum 10K views, $10 minimum and $500 maximum per video.
- **Audience:** at least 50 % from native English-speaking countries.

## Sources
- **Ohnepixel VOD:** v2952001871, live on 2026-12-07. Chapters: Counter-Strike, Just Chatting, then **Fortnite from 7804 s**.
- **Caedrel VOD:** v2951862789 (Fortnite from 25369 s).
- **Downloading:** `tools/twitch_window.sh <vod> <format> <start> <end> <out>` downloads only the 10 s fMP4 segments it needs,
  and also works while the stream is still live. ffmpeg -ss on Twitch's EVENT playlists walks every segment from the start and stalls.
- **Finding moments:** today's chat clips, from `yt-dlp --flat-playlist -J "https://www.twitch.tv/ohnepixel/clips?filter=clips&range=24hr"`.
  The clip `timestamp` minus the stream start gives the VOD offset (roughly the clip's end).
- **Layout:** Ohnepixel's facecam sits at x 0-445, y 307-614 of the 1080p frame. Cams cut between gameplay (cx ~1000) and the facecam (225, 460, zoom 2.7).

## Clips (batch 1, 2026-12-07)
- **bar_op_worthy:** the new hammer: "You're not yet worthy!", both try to lift it, chat says you need Infinity level.
- **bar_op_hammer:** "I picked up the hammer… I don't know how", the throw comes back, ground slam, "Twitch clip that".
- **bar_op_vault:** Infinity tower loot: gold, purple, "never seen that", powerful revolver.
- **bar_op_miku:** golden Miku, 1 in 5, "you can never get it again", "crying on Twitter".
- No image pop-ups (the brief bans logos and non-stream footage); emoji pops only.

## Lessons
- A 2880x1620 source failed in Remotion (the compositor dropped frames) with only ~4 GB of disk free. Use 1080p sources for 1080p streams.
- Shifting edit times after trimming a piece: use the snapped piece length from the prep output, not the cfg numbers.

## Batch 2 (2026-12-08, new streamer format: `kreek/split_build.py`, layout "stack")
- Chat clips with views for the whole Dec 7 VOD (Fortnite 7804-16860 s):
  thor hammer 787, flying 591, worst fps player 460, Caedrel FACEPLANT 378, win 369, lol 366, W CLUTCH 203.
  Clips past 16860 s are later streams: not allowed.
- **op2_win** (VOD 15251-15330): the first Infinite Royale win, then "continue run… let's go", then the Infinite intro.
- **op2_storm** (13329-13377): "look at my HP and don't smile", eliminated by the storm, placed #2, "I thought I was in zone".
- **op2_bubble** (14040-14071): knocked and crawling, "don't move", insta bubble shield, zip line.
- **op2_math** (15385-15409): "different types of infinities… in math", then "do we now get Thor's hammer?".
- Skipped the "please what" / faceplant moment (12170-12190): the user's friend already clipped it (gm2_please).
- **Phrase captions:** they break at piece cuts and on repeated lines ("don't move don't move"). Callouts inside a full-frame
  face beat sit under the face. An ending over a white game flash uses aura_crimson_bevel (gold sweep vanished on white).
