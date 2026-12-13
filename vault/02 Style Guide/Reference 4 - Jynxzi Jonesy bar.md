---
tags: [style, reference, streamer, jynxzi]
date: 2026-12-13
---
# Reference 4: Jynxzi "Jonesy statue" edit with a hook bar (user training, 2026-12-13)

Back to [[START HERE]] · related: [[Reference 3 - Ohnepixel split]], [[deagzzz text styles]]

- **Source:** the user's upload `footage/ref4/ref4.mp4`, 576x768, 16.3 s. It is another editor's cut of the same Jonesy moment
  that we clipped as jyn_jonesy.
- **User decision (2026-12-13):** "let's make the Jynxzi clips with a bar now". Jynxzi clips use this layout from now on.
- **Layout:**
  - a black hook bar on top (about 14 %);
  - the facecam (about 36 %);
  - gameplay (about 50 %).
  - Our version is `"layout": "stackbar"` (1080x1920: bar 270, facecam 700, gameplay below).
- **Hook:** two lines, uppercase, bold italic (we use Poppins ExtraBold Italic: `"hook_style": "caps"`). It ends in an emoji pair:
  `"hook_emoji": ["1f62d", "1f480"]` (😭💀).
- **Captions:** deagzzz text on the seam that **builds up one word at a time** inside a phrase ("YO" → "YO IS" → … ;
  "WAIT WHO" → "WAIT WHO IS THAT?"), one style per phrase. Turn this on with `"build_up": true`.
- **Callouts:**
  - red / orange *ASTERISK* narrator lines just **under** the seam (*SEES THE STATUE*);
  - they build word by word too;
  - unlike Reference 3, the speech captions stay on screen while a callout runs.
- **Emojis:**
  - big Apple emojis over the gameplay: 😭 on the reaction, 💀 on the elimination (`"emoji": [[t0, t1, code, "game"]]`);
  - a 😭💀 pair on the ending (`"end": {"emoji": [..]}`).
- **Ending:**
  - a full-frame facecam push-in, soft and tight, holding the punchline callout (*THIS IS FORTNITE*) for 1–3 s;
  - then a fade.
- **Structure of the reference:**
  - cold open on the question ("Yo, is that Jonesy?");
  - the back-and-forth ("that's not Jonesy… no, that is");
  - a non-sequitur ("why are you drinking a drink?") during the elimination ("YOU PLACED #17" + 💀);
  - the punchline end card.
- **Clips made in this style:** jyn_jonesy_bar, jyn_clutch_bar (2026-12-13).
