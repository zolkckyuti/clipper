---
tags: [style, reference, ohnepixel, split, streamer]
date: 2026-12-08
---
# Reference 3: Ohnepixel "gm2_please_v5" (a friend's clip, user training 2026-12-08)

Back to [[START HERE]] · [[deagzzz text styles]] · [[Bar style]] · campaign: [[Ohnepixel Fortnite campaign]]

The user sent a friend's Ohnepixel clip "for training". The file is kept at `footage/ref3_gm2_please_v5.mp4` (gitignored,
re-upload in a new session). Key frames are in `vault/assets/ref3/gm2_please_frames.png`.

## Specs
- 1080x1440 (**3:4**), 30 fps, **11.3 s**, about 13 Mb/s.
- Source: the Dec 7 Ohnepixel x Caedrel Fortnite co-stream.
- Speech: "F*ck me in the ass, please!" at 0.4 s, then "I'm down in the vault. Is that you?" at 6.3 s.
- Between the two lines there is no speech but the audio never drops (about -17 dB). Game audio carries the silent beats.

## Layout (measured)
- **Split screen, no black bars, no hook text.**
  - Facecam fills the top panel (rows 0-715, the whole 452x302 facecam box scaled about 2.4x).
  - Gameplay fills the bottom panel (rows 725-1440). It is cropped so the streamer's own facecam overlay is not in it.
- **Divider:** a thin light line on the seam, rows 715-725, white at about 40 %.
- **All text sits on the seam** (y 720), centred, deagzzz styles, Lemon Milk caps.

## Beat by beat
| time | picture | text |
|---|---|---|
| 0.0-1.5 | split; gameplay death/explosion, then the character | "F*CK" (coral, white stroke = red_stroke_lime line 0), "IN THE ASS" (lime = red_stroke_lime line 1) |
| 1.5-3.8 | gameplay **freezes in black and white** with a slow push; facecam keeps playing; **4 Apple hearts** at the top of the facecam drain red -> black | "*NO CONTEXT*" typed in (checking_orange_type), no speech captions |
| 3.8-6.1 | **facecam fills the whole frame**, tight on the face (about 5x), slowly pushing in | "*BRO FORGOT STREAM WAS LIVE*" typed, small, under the face (y ~1050) |
| 6.1-8.5 | split again | "IN THE VAULT!" (cyan_italic), "IS THAT YOU?" (pink_italic) |
| 8.5-11.3 | gameplay punched in on the character; 🤣 just above the seam | "*CHAT HEARD EVERYTHING*" (aura_crimson_bevel), then a **fade to black** over the last ~0.5 s |

## What makes it work
- **The cold open is the funniest line**, out of context, with no setup and no hook bar.
- **The narrator does the joke.** The streamer says one line; the *ASTERISK* lines (*NO CONTEXT*, *BRO FORGOT STREAM WAS LIVE*,
  *CHAT HEARD EVERYTHING*) tell the story. When a narrator line is up, there are no speech captions.
- **Captions are short phrases** (1-3 words), a new deagzzz colour each time, with swears censored (F*CK).
- **Picture changes every 1-2.5 s** by switching layout: split, B&W freeze, full-frame face, split, punch-in.
- **Short:** 11 s.

## Rebuilt in the repo
- **Template:** `src/split/SplitClip.tsx`, comp `Split-<name>`, 1080x1440 60 fps.
- **Build:** `kreek/split_build.py` (cfg `"split"` block). It makes:
  - phrase captions, censoring and styles;
  - `callouts` (speech captions are hidden under them);
  - `full` beats, centred on the face with Haar;
  - `bw` freeze stills (`public/split/`);
  - the `hearts` row (Apple 2764 / 1f5a4);
  - `emoji` above the seam;
  - the `end` line with emoji, then the fade.
  - It runs the retention lint and the CC check.
- **Render:** `kreek/render_split.sh <name>`.
- **Gameplay framing:** the gameplay crop always stays right of a left-edge facecam box (zoom at least 1.15 on Ohnepixel's layout).
- **Not reproduced:** the white anime speed lines on the B&W freeze. They are an overlay we don't have in the repo (no self-made
  elements). Add one if the user provides it.
- **Test:** `split_op_worthy`, the "not worthy" hammer clip re-cut in this style (2026-12-08).

## User decision (2026-12-08)
- Streamer clips use the **KreekCraft layout**, `"layout": "stack"` (the default).
  - 1080x1920: a 200 px black hook bar (two-line question hook, Montserrat 800 + Apple emoji), facecam 1080x700,
    a 6 px divider, gameplay 1080x1014.
  - The friend's 1080x1440 frame is kept as `"layout": "split34"`.
- Editing follows this reference on top of our pipeline. Captions are **phrases of 1-3 words** (this overrides one word at a time for
  streamer clips).
- cfg keys: `hook`, `hook_emoji`, `hook_stake`, plus everything above. The test clip `split_op_worthy` was re-rendered in the stack layout.
