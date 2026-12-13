---
tags: [project, campaign, jynxzi, fortnite, reachclipping]
date: 2026-12-12
---
# Jynxzi Gaming campaign (Reach Clipping, Content Rewards)

Back to [[START HERE]] · style: [[Reference 3 - Ohnepixel split]] + [[deagzzz text styles]]

- **Campaign:** contentrewards.com/c/campaigns/1a79f7f8-…, "$15,000 Jynxzi Gaming Campaign".
  - **Pay:** $1 per 1K views, $10 minimum and $500 maximum per platform. TikTok, IG Reels, YT Shorts and X only.
  - **Rules page:** reachclipping.com/Jynxzi.
- **Rules:**
  - **Source:** footage only from Jynxzi's **Fortnite stream on Friday Dec 11, 6–8 pm ET** (VOD 2955962691). The Fortnite chapter
    starts at VOD 9425 s, about 6:40 pm ET (the stream's clock overlay read 6:59 PM at VOD 9900). 8 pm ET is about VOD 13560.
    Older streams and other creators are not allowed.
  - **Focus:** Jynxzi plus **Post Malone's new skins** or the **new Battle Royale First Person mode** as the main subject.
  - **Footage:** stream footage start to finish. No unrelated hook or filler footage, and **no logos of any kind**.
  - **Hashtags:** **#PostMalone #Jynxzi** are required. #Fortnite is optional; the user's brief asks for it, so use all three.
  - **Tone:** nothing that shows Jynxzi, Fortnite or Post Malone in a negative light. No hate farming. No AI-generated content.
  - **Audience:** 50 %+ native English-speaking. The account niche must not be vastly different.
  - **Payout:** minimum 10K views. Submit within 30 minutes of posting. One strike and you're out.
- **Account:** the user is rebranding their Speed clipping account to Jynxzi (2026-12-12).
- **Layout (user 2026-12-12):** the KreekCraft stack, but full 9:16. That is `"layout": "stackfull"` in the cfg "split" block:
  the facecam fills the top 860 px, the gameplay is below, and the two-line hook sits on the top of the facecam
  (`src/split/SplitClip.tsx`).
- **Facecam:** a green-screen cutout at the bottom left of the stream, box [0, 620, 580, 460] in 1080p. In the locker shots the skin
  stands above the facecam on the left, so jyn_posty uses face x = 1. That turns off the "gameplay stays right of the facecam"
  clamp, and the cam crops above the facecam (cx 620, cy 330, zoom 1.6).
- **Download:** `tools/twitch_seg_window.py <vod> <format> <start> <end> <out>`. It handles TS playlists such as Audio_Only and
  reads the real segment lengths. `tools/twitch_window.sh` only handles fMP4.
- **Clips (2026-12-12):**
  - **jyn_posty:** the Post Malone skin in the locker. Cold open: "Bro, Post Malone's a Cowboys fan. GG. I'm sorry." Then
    "this is really customizable", the tee number, "CeeDee Lamb jersey… it says Posty" and "come on Post Malone, you cutie pie".
    The Cowboys line is football banter. If the reviewers read it as negative, re-cut the clip to open on "this is really customizable".
  - **jyn_tilted:** First Person Friday squad fill. A random teammate says "I'm probably better than you… Tilted has been gone for
    years, buddy". Jynxzi answers "look down right there", and the kid says "I thought that was Tilted for a second… you got me".
- **Batch 2 (2026-12-12):**
  - **jyn_champ:** a First Person squad-fill random claims "1.9 KD champ"; Jynxzi quizzes him (main operator, Stompn) → "probably
    cheating".
  - **jyn_fit:** "most customizable skin they've ever added? He has like 30 options" → builds the fit in the locker → "I look swagged
    out". Composite `footage/jyn/fit_mix.mkv`; locker cam cx 840.
  - **Lessons:**
    - The cfg `fix` keys are punctuation-stripped lowercase words.
    - `merge` phrases must match the stripped tokens ("1 .9" becomes "1", "9"), so patch the prep JSON words when they don't.
    - A composite source needs the split `cuts` set by hand, in both the cfg and `src/byb/ae/<name>.json`.
- **Batch 3 (2026-12-13, virality push):**
  - **jyn_clutch:** "BRIAN HELP!" build-fight panic as hearts drain, then a black-and-white freeze on the elimination,
    *2ND PLACE*, and "I got 1v4… would you have clutched that?" on the full-frame face, which asks the viewer to comment.
  - **jyn_jonesy:** a Jonesy statue in First Person mode, "long live Jonesy", 13 s.
  - The post-match survey screen hides the facecam, so put the closing lines on a full-frame face beat.
- **2026-12-13, bar style (Reference 4):** jyn_jonesy_bar, jyn_clutch_bar (layout stackbar, caps hook + 😭💀, build-up captions).
  - Remotion does not serve symlinks from `public/byb3`. To reuse a prepped source under a new name, hard-link it with `ln`.
