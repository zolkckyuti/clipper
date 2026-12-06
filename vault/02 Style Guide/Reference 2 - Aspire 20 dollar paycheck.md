---
tags: [style, reference, aspire]
date: 2026-12-06
---
# Reference 2: "Speed tried showing his mom his $20 AdSense paycheck 😂" (user, 2026-12-06: "like this video, use this as a reference")

Back to [[Bar style]] · [[Retention playbook]] · file: `.work/ref3/ref.mp4` (720x960, 30 fps, 20.6 s; gitignored)

## Beat by beat
| t | spoken | on screen |
|---|---|---|
| 0.0 | "My mom did find out I was doing YouTube." | Hook box top-left (white box, black bold italic caps, 😂) for ~2.5 s; tight face crop; one-word captions start at once |
| 1.6 | "…doing YouTube" | 💀 emoji pop on the face |
| 2.1–4.4 | "She just reacted as a regular parent." | blur-zoom transition; green tint + red curved arrow on the face for "regular parent" |
| 5.0–7.0 | "Whoa, my kid is on the internet. What is he doing?" | 😂 emoji pop, chromatic hit on the cut |
| 7.7–10.0 | "My mom is from a generation… no social media." | angle change; blue/yellow keyword colours |
| 10.4–13.5 | "Look mom, this is my $20 Google AdSense paycheck." | full-frame green flash; "$20" green; punch-ins |
| 14.0–15.0 | "Look, look, look, this is my paycheck." | fast punch rhythm |
| 15.4–17.0 | "But it just wasn't really clicking with her." | yellow tint, red circle on his face, 💀 pop |
| 17.5–20.6 | (laugh) | end card: "$20 PAYCHECK" in green glow + 😂 pop, held, snow particles over the picture |

## What to copy
- **Story hook with a number and a funny stake:** "Speed tried showing his mom his $20 AdSense paycheck 😂". Opening line states the
  situation in second 0; the payoff (mom didn't get it) lands at ~80 %.
- **Captions:** 1–3 words build, bold italic caps, one keyword coloured (green money, yellow, blue, red) with glow, centred on the face.
- **Reaction pop-ups on nearly every beat:** big Apple emoji (😂 💀) ~300 px, red arrow / red circle pointing at the face,
  full-frame colour tints (green, yellow), zoom-blur and chromatic cuts.
- **Tight face crops** with punch-ins every 1–2 s; the Aspire logo as a soft watermark under the face.
- **End card:** the punchline phrase held in big coloured text with an emoji, over a snow overlay, to the end (loop).

## In the pipeline (BarClip / bar_build cfg "bar")
- `emoji_words: {"WHOA": "1f602"}` big emoji pop on a word · `pointers: [[t0, t1, "arrow"|"circle", x, y, w, rot]]`
  (`public/res/arrow_t.png`, `circle_t.png`, cut from the repo's `circle_arrow.png`) · `endcard: {"t": 17.5, "words":
  [["$20", "green"], ["PAYCHECK", "green"]]}` (copied caption system, holds to the end) + vipfx snow overlay · `flash` tints.
- Open question for the user: this reference is a full 3:4 face crop with a white hook box shown for 2.5 s, not the bars +
  1080x1080 layout. Until the user says otherwise the bar layout stays and these elements are added inside it.
