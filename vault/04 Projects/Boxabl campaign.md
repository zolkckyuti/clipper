---
tags: [project, campaign, boxabl, clipfarm]
date: 2026-12-18
---
# Boxabl (ClipFarm, Content Rewards)

Back to [[START HERE]]

- **Brief:** Google Doc "CLIPFARM × CLIPPER BRIEF – BOXABL" ($0.50 per 1K, $500 max per clip). Footage list: Doc "BOXABL Content To Clip".
- **Rules:** tag @boxabl in every caption (X uses the tracking URL); the caption must be about Boxabl (Casita, foldable home, factory);
  show the whole home and name BOXABL on screen or spoken; positive only; no Kanye; never mention the stock or ticker; auto-captions must
  spell BOXABL right; no other brand watermarks; no story boosting; 40 %+ T1.
- **Footage:** mostly YouTube (bot-checked here). User Drive folders hold the clips: 1XrfBdpDgkQb_Dq6ZVZaPeOuLa6ZElwK7 (short clips:
  Rogan, Airrack, FaZe Rug, Post Malone, Graham Stephan…) and 1sxVPLeJR9vuaR3H2mEtJNXzs7T0fEV2y (long-form tours, factory updates, Elon).
  Downloaded to `footage/boxabl/` with yt-dlp on the Drive view URL.
- **Winning formats (user's reference video):** clean title hook on top + content in the middle (= our bar layout); full-screen Airrack
  with SFX and trending audio; news-style Elon coverage. Viral lines: FaZe Rug "the first prototype… one of those three went to Musk".
- **Clips:** bx_cars (2026-12-18): FaZe Rug tour, six cars stacked on the roof, a car dropped from 50 feet (rug11.mp4). FaZe's clips
  have burned-in subtitles near the bottom: keep the crop above them.

## Batch 2026-12-22 (second)
- **bx_hour** (Enes Yilmazer tour + Graham Stephan b-roll, both from the brand's short-clips folder): the unfold in under an hour.
  The $50,000 figure is the one spoken in the original video; the YT description says so.
- Short clips: https://drive.google.com/drive/folders/1XrfBdpDgkQb_Dq6ZVZaPeOuLa6ZElwK7 · long-form:
  https://drive.google.com/drive/folders/1sxVPLeJR9vuaR3H2mEtJNXzs7T0fEV2y
- Unused: "This is a really small house. Less is more." (air2), "15,000 pounds" (rug12).

## Batch 2026-12-27 (three clips, `kreek/bx_build.py`)
- Campaign page now says $1.00 per 1K, $3 minimum, $500 max per clip (the brief doc shows both $1.00 and $0.50).
- `bx_build.py` cuts a mix from speech lines (snapped to word times) with b-roll on top and writes the cfg; re-run it, then prep_ae, bar_build, rend.
- **bx_night** (Airrack, `hotel.mp4`): slept in the same tiny house model Elon Musk owns. All shop, hoodie and giveaway parts are cut.
  Do not say he slept in Musk's own house: it is the same model. "Less is more" text sits at 7.6 s of the source.
- **bx_beams** (Enes Yilmazer, `inside.mp4`): six steel I-beams, because they are the hinges the house folds on.
- **bx_kitchen** (Enes Yilmazer): a full kitchen, bathroom and queen bed inside one shipping box, then the unfold and the tour.
- Footage folders (brand's approved Drive): long tours 1sxVPLeJR9vuaR3H2mEtJNXzs7T0fEV2y, most viewed shorts
  1ajmV9v5Q-3Sql3mXb3Vt6qM3IHJIOn1I, whole drive 14hsa8iKW0kFY9yAZBTsTUvxr_lgoGelk. curl gets "Quota exceeded"; yt-dlp on the Drive view URL works.
  Clean unfold time-lapse without text: `top/07.mp4`.
- Unused: Casitas at the EDC festival (`top/edc.mp4`), "a house every 90 minutes" and "from a tiny home to a mansion, like Legos" (ep6 430-449 s).
- Before rendering: a new `music` name needs its `public/tl/music/<name>.wav` (convert from `public/music/*.mp3`), and every emoji code must exist in
  `public/emoji-ios/`; either one missing makes the render fail. Keep clips at 20 s or less (retention lint).

## Batch 2026-12-28 (one clip)
- **bx_three** (BOXABL's own factory update, `ep6.mp4` 404-450 s, plus their Casita tour `tour24.mp4`): three 20 by 20 room modules stuck
  together into one home with a kitchen, two extra bedrooms and a patio, ending on "from a tiny home to a mansion". Song: joyful-chess.
- Watch the TVs in `ep6.mp4`: a movie scene plays in the living room (78-81 s) and a basketball broadcast on the patio (68-71 s, left side).
  Neither is Kanye, but frame them out.
- Good clean shots: joined home outside 73.5 s, living room 75 s, bedroom 81.6 s, bunk room 83.25 s, patio 68.4 s (right side), three different
  unfolds at 9.0, 10.0 and 11.0 s, building render 447.9 s.
- Still unused: Casitas at the EDC festival, "a house every 90 minutes".

## Batch 2026-12-30 (one clip)
- **bx_edc** (`top/edc.mp4`, BOXABL's own Camp EDC reel, with the founder's voice from `tour24.mp4` and `ep6.mp4`): real houses next to the dome tents,
  the tour inside, then the answer: they arrive folded. Song: midnight-club. The reel has no speech; its unfold (9.45-11.5 s) carries a logo at the
  top that the square crop leaves out. Do not claim that visitors could rent them: no source says so.
- `bx_build.py` now always writes BOXABL in capitals and stops a line before the next word starts.
- Still unused: "a house every 90 minutes" (`inside.mp4` 467-477 s; close to bx_hour, so give it a factory angle).

## Batch 2026-12-30 (second clip)
- **bx_minute** (`ep6.mp4` 30-35 s + `inside.mp4` 458-483 s, factory b-roll): a car every minute, so why not a house? First house three weeks, then
  every 90 minutes at full production, then around 15 minutes with factory two. Song: eclipser. The 90 and 15 minute figures are plans spoken in the
  tour, so the clip keeps the conditions in the speech and the end card says THE GOAL; never state them as today's speed.
- With this, "a house every 90 minutes" is used. Still unused: "250,000 pounds of pressure" panels (`inside.mp4` 218-234 s, thermos and igloo line),
  "stack them up to five stories" (560-575 s), the giant window and back yard door (`tour24.mp4` 207-291 s).

## Batch 2026-12-30 (third clip)
- **bx_press** (`inside.mp4` 214-234 s and 406-409 s, Enes Yilmazer's factory tour): wall panels pressed with about 250,000 pounds, then "you're living in a
  thermos / an igloo cooler", ending on the finished home. Song: montagem-alquimia. The press itself is at 221.2-225.2 s; the finished home with the
  brand's flag at 790.4 s. Still unused: "stack them up to five stories" (560-575 s), the forklift pockets (259-285 s), the giant window and back yard door.
- Audience rule, rechecked in the brief: 40 % T1 (US, UK, CA, AUS); no age or gender rule.
- `tools/popup_img.py` hung on Wikimedia's rate limit (429); emoji from the repo were used instead.

## Batch 2026-12-30 (Elon Musk clip; Speed and MrBeast asked for)
- **bx_elon**: Elon Musk on the Full Send Podcast ("I actually have a BOXABL", "I don't actually stay in the BOXABL", "I use the BOXABL as my guest house")
  over the brand's own film of the delivery to SpaceX. Song: lose-you-adturnup. Files in `footage/boxabl/elon/`: `clip` (640x352, whole talk), `guest` and
  `hot` (1080x1920, sharp), `deliver` (the delivery and unfold; a QR code shows at 26-28 s, leave it out). Avoid the "hot boxing" line and the talk about
  his other small house: that one is not a BOXABL.
- **IShowSpeed and MrBeast are not in the approved footage** (checked 2026-12-30): no file name in the brand's Drive (every subfolder, about 14,000 entries)
  or in the content doc names them, none of the 50 numbered "Most Viewed Shorts" shows or mentions them, and a web search found no BOXABL video with either.
  Files called "Speed" are about install speed. Their own videos are not approved, so do not use them, and never suggest that they back BOXABL.
- Stars who are in the approved footage: Elon Musk, FaZe Rug, Post Malone, Airrack, Joe Rogan, Graham Stephan, Enes Yilmazer.
- The newer brief (PDF in the Drive) says that a Casita unfolding on top of a clip from a most viewed video tends to go viral.

## Batch 2026-12-30 (FaZe Rug and Post Malone, in place of Speed and MrBeast)
- **bx_secret** (`rug13.mp4` + `sh23.mp4` = short 23 of the Drive): the top-secret owner; BOXABL's founder jokes about a satellite laser beam; answer: Elon Musk.
  Song: sigilo. FaZe Rug's files have burned-in subtitles: `bx_build.py` crops an 810 px square above them.
- **bx_malone** (`malone.mp4` + `sh43.mp4` = short 43): "those BOXABL houses are so cool", then the box arrives, unfolds, kitchen and bed. Song: taktak.
- **Who says what in `malone.mp4`:** Post Malone says "those BOXABL houses are so cool" (0-2.1 s) and is on screen for "it's so cool" (5.6 s). The line "so easy to set
  up… like you just order it on Amazon" (2.4-5 s) is said by the man in the beanie. The captions of the older bx_post give that line to Post Malone: that is wrong.
- Rug's "how many tries did it take to break it? Two" (`rug11.mp4` 31-38 s) is still unused.

## Batch 2026-12-31 (Elon Musk again: "use the biggest name")
- **bx_box**: the giant box on a truck next to a SpaceX rocket, then the wall folds down and becomes the floor. Voice E tells it over the brand's own delivery film
  (`elon/deliver.mp4`), then Elon Musk ("I actually have a BOXABL, yeah") and the founder ("It's now in his backyard of his main house in SpaceX, Texas",
  `rug13.mp4` 20.06-23.2 s). Song: uranium. The voice is `kreek/clips/bx_box.vo.mp3`; `footage/boxabl/vobox.mp4` is that audio on black.
- "What do you think of the BOXABL? Yeah, it seems good" is already in bx_elon: do not offer it as unused.
- Famous people in the approved footage, most famous first: Elon Musk, Post Malone, Joe Rogan's podcast (Rogan is not on screen, his guest Rick Caruso is, and the talk
  mentions his campaign, so cut that), FaZe Rug, Airrack, Graham Stephan, Enes Yilmazer, Orkun Isitmak (YouTube only, not downloaded).
