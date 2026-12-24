---
tags: [project, campaign, backyardbreaks, byb]
date: 2026-11-21
---
# Backyard Breaks x ClipHouse

Back to [[START HERE]] · style: [[VverPaldo style]] + [[KreekCraft GTA 6 campaign]] energy

- Tracker (source of truth, footage + values): Google Sheet 1eX0vqF73N9x2gtkRbalnKMHRd3nbd-CEv0Rt4D2glM4 — tabs: 1203111212 historical big pulls (value column!),
  1029565171 "most important" Trevor Lawrence stream moments (no card values), 133317179 recent moments (980 rows, PSA column), 183567664 published viral references (not footage).
  Export: `…/export?format=csv&gid=<gid>`. Drive footage: `drive.usercontent.google.com/download?id=<id>&export=download&confirm=t`.
- Guides: SOP doc 1dG6Moh7TzSKqKfHtB_QL8HngdG_y015Q, brand/niche guide 1iGL3Px-ymZSCK36iE5jKv9W6vpT5bX_i.
- **Rules:** caption has **@backyardbreaks AND #BackyardBreaks** (3–5 hashtags: `@backyardbreaks #BackyardBreaks #BBPulls #Whatnot`), ≥15 s, 9:16 1080x1920,
  hosts' real audio, one moment per clip, only tracker footage, **price on screen = tracker value** (ranges ok / "$100K+"), no other streamers/celebs, nothing that makes hosts look bad,
  account name has BYB/Backyard Breaks, bio `whatnot.com/invite/backyardbuzz`, ≥50 % US, don't reply to comments/delete, screen-recorded analytics proof per clip (form), $2/1K, $250 max.
- Caption formula: [value/rarity] + [reaction] + "Watch the next break live on Whatnot 👇" + tags. First 3 s = money/rarity/reaction/tension.
- Template `src/byb/BybClip.tsx` (comps `Byb-<name>`), configs `kreek/clips/byb_*.json` (prep via `kreek/prep_v2.py`, snap via `kreek/snap_segs.py`), render `kreek/render_byb.sh` → `renders/byb_<name>_1080p60.mp4`.
  Look: hook text + green price badge + rarity pill, captions in the band between host cam and card, zoom into reactions (`react`) and cards (`byb.cards`),
  **rotating transitions at every cut** (zoom-blur / whip pan / flash+shake, whoosh), phonk ducked under hosts, sfx: FAHH, deep boom, cash-register cha-ching (price + reveal), crowd "ooh", air horn
  (all ElevenLabs-generated in `public/byb/`, gitignored).
- **Never put the price on the wrong card:** hosts often hold OTHER cards while describing the chase → `byb.price_hide` windows (Flagg until the pink Papa appears at 48.0 s; Star Wars until the triple auto at 57.5 s).
- Batch 1 (2026-11-21): **clark** ($234,000 gold vinyl auto 1/1 — host jumps in the trash can), **flagg** ($100,000+ Papa auto 1/1 — "we do that!"),
  **dart** ($200K–$250K Papa auto 1/1 — "I wasn't leaving without hitting it"; skipped his Superfractor line, different tracker row/value), **starwars** ($12,000+ triple auto super 1/1 — delayed realization).
  LeBron triple logoman ($2.4M) is a 15-min horizontal multi-cam recording; reveal ~9:00–9:50 needs frame-by-frame check before clipping.

## 2026-11-21 — Trevor Lawrence batch (5 clips, 1080p60) — `src/byb/TrevClip.tsx`
- User: 5 × 1080p Trevor Lawrence BYB clips (NBA GOAT + anything Trevor), follow the BYB Whop/Content Rewards rules, copy the *approach* of youtube.com/@backyardbreaks_clipzz
  (YouTube download is bot-checked from the cloud box → studied titles + thumbnails only): formula "The #1 Football Player / Trevor Lawrence … 💀 @BackyardBreaks",
  16:9 footage centred in a 9:16 frame, white title on top, word captions, meme cutaways. Their best: PSA 10 celly 24k, coaches/left 12k, autograph roast 7.9k, sPnX late auto 5.5k, GOAT 4.9k.
- Footage = tracker tab 1029565171 (19 Drive clips of the 10.20.26 stream, Grant + Bugsy "Traveling Trevors" in wigs). Downloaded 8 → `.work/tl/src/`. ("trevors" Drive file is actually the roll-left story.)
- New template **TrevClip** (comps `Trev-<name>`): blurred backdrop, 1080×1150 footage panel with `focus` keyframes [t, cx, cy, zoom] (eased 0.35 s reframes onto the speaker),
  punch-ins, react zoom, rotating cut transitions, freeze stamp, pop-ups, emoji `stickers` (public/emoji-ios), named `sfx` from the user's pack (public/sfx2), phonk from the
  user's library (public/tl/music/*.wav, loudnorm −20), captions at y≈1040 (user: middle-center, slightly below). beats.py now anchors focus/stickers/sfx. Render `kreek/render_trev.sh`.
- Clips: **goat** (6-s silence → "gotta be Matthew Dellavedova"), **celly** (PSA 10 celly), **josh** (Josh Allen true gold → "the real Josh Hines-Allen before he changed his name"),
  **ticket** (Grant gifts Trevor his own signed national-championship ticket — he never had one), **sig** (goated pen → Peyton Manning called him about signatures).
- Skipped the Anthony Richardson autograph roast (respect) and anything already posted as-is by the reference channel's edit; no price badges (Trevor tab has no card values).

## 2026-11-22 — Trevor batch 2 (5 clips, 1080p60) — "keep milking Trevor, make them different, high effort"
- User: same format, add flashes but **ONE colour only per clip** (not the blue/red/green cycle of the Kreek Day 4 edit). TrevClip `flash_color` (blue|green|red) +
  `flash` times; hit tints (vv.red/green) also switch to that colour when flash_color is set.
- **Cold-open hooks** (punchline first → "⏪ rewind" pop → setup → payoff). When the hook's source window overlaps a story segment, snap_segs transcribes those words twice →
  dedupe the snap words (same word within 0.15 s) before prep, or captions show "65 65".
- Clips: **tl2_goat** (green; hook "gotta be Matthew Dellavedova"), **left** (red; throws better moving left — youth coaches only rolled right; superfan "best QB I've ever seen"),
  **presnap** (blue; "50–65% of the time"), **peyton** (green; texts Peyton, called him when his rookie year wasn't going well, Peyton led the league in INTs),
  **redeem** (red; late autograph $20K → $500, "your most expensive sale ever").
- Skipped: playbook segment (only first 60 s has speech, dry), golf dream 4 (not downloaded).

## 2026-11-22 — Trevor batch 3 (3 clips) + Boeshi batch 3 (2 clips)
- Trevor: **golf** (green; dream foursome → "throw Jesus in there", Tiger the GOAT), **coen** (blue; Liam Coen taught him more in one year — "yeah, definitely" → defensive recognition),
  **packs** (red; "we made T-Law packs, every pack you open would be a Trevor Lawrence… kind of weird"). Used single-pass txw words (no snap_segs) → no duplicate words with cold-open hooks.
  Long single-word captions (backyardpacks.com) overflow → split the token.
- Boeshi (KreekV2 now has `flash_color` too): **bo3_looks** (blue; "I don't identify as a freaking looksmaxxer"), **bo3_plane** (red; "let's do a flip… God I'm gonna die… we did not do a flip").
  No new Boeshi VOD since v2935956182. Use single-pass transcription of the whole window when a hook overlaps a story segment.
- Skipped: Rogers Realm ("we should box him"), enters-room (13 s, chant only), Davis Mills roast.
- Disk: deleted old delivered 4K renders; restored tracked renders (renders/kreek_*_v2/vv) from git rather than committing their deletion.
- 2026-11-23: user — **no BYB clip has reached 1.5k views (payout threshold)**; best was the 17 s GOAT (1.4k). Going shorter (15–20 s, BYB minimum 15 s) with the strongest first second.
  **tl_mills** (17 s, blue; Davis Mills pull → "longer neck than Mike Glennon"), **tl_tiger** (23 s, green; Grant gives Trevor the Tiger Woods game-worn auto he kept 4 years → "That's for me?").
  Advice given: Shorts are judged per video (viewed-vs-swiped ≥70 %, avg % viewed ≥90 %), keep one niche per channel (a KreekCraft clip on the BYB channel got 7 views), cross-post.

## 2026-12-04 — Trevor in the AE podcast style (PodClip, comps `Pod-tl-tt`, `Pod-tl-pb`)
- User: "make 2 more byb x trevor lawrence clips… full 9:16 after effects style edits".
- Most Trevor tracker moments were already clipped. The unused ones:
  - "traveling Trevors" (Drive 1aWNtQT…, 58–108 s): Trevor sees their videos in his Instagram algorithm, "these guys are whacked… pretty funny… we need more Jags fans";
  - the playbook explainer (Drive 1Ye7w4m…, speech only 0–62 s).
- The source is a single wide 1080p shot of three people. pod_cam frames each speaker:
  - Grant (left) asks, Trevor answers;
  - prep upscales to 2880×1620 with lanczos and light unsharp;
  - zoom 1.35 keeps Trevor's face and upper body.
- There is no BYB logo file in the assets, so PodClip `brand` draws an "@BACKYARDBREAKS" wordmark.

## 2026-12-09: Trevor batch 4 (Bar style, deagzzz text)
- **bar_tl_celly** (cold open "10-10" → the PSA 10 celly pitch → "I like that").
- **bar_tl_peyton** (cold open "I talked to him when it was not going well" → *PEYTON MANNING* reveal).
- **Lessons:**
  - 2880-wide prepped sources fail in Remotion here: use `scale` [1920,1080] for 1080p sources.
  - Whisper writes "selly" for celly: add cfg `fix`.
  - Put cut boundaries in word gaps. The snap otherwise pulls in neighbours ("season", a doubled "well").

## 2026-12-12: Trevor batch 6 (Bar style)
- **bar_tl_closet** (ticket.mp4 50–75: big-game jerseys in his closet → never had his national championship ticket → "1-of-1 Clemson").
- **bar_tl_coen** (coen.mp4 6–37: "Liam Coen has taught me more…" → "Yeah, definitely" → defensive recognition).
- **Lessons:**
  - Whisper sometimes squashes a question into 0.05 s. Spread those word times in `src/byb/ae/<name>.json` before building.
  - Back-to-back words with no gap make the cut snap jump to the next gap; list the snapped boundary in `cut_ok`.
- **Disk:** chromium refuses to render under about 1 GB free. Delete delivered renders and prepped sources (`public/byb3/*_src.mp4`, gitignored).
- **2026-12-14 batch 7:** bar_tl_golf (dream foursome → "throw Jesus in there" → Tiger, the GOAT, with a Tiger cutout) and bar_tl_josh
  (Josh Allen true gold → "the real Josh Hines-Allen before he changed his name", with a Hines-Allen cutout). Both were older moments,
  first clipped in the Nov style.
  - Small.en transcripts: `.work/tl/src/golf_s.words.json` and `teammate_s.words.json`.
  - Never merge words into one multi-word token: the caption renders without spaces. Split it back in the prep JSON.

## Posting text rule (user, 2026-12-18)
- Every BYB x TL post: the clickable `@backyardbreaks` handle in the YT description (on its own line, "Follow @backyardbreaks for more breaks."), and `#Whatnot` in the IG caption, the TikTok caption and the YT description.

## YT description format (user, 2026-12-21; replaces the 2026-12-18 line)
```
(clip context). Watch the next break live on Whatnot.

Follow @BackyardBreaks for more breaks.

#BackyardBreaks #TrevorLawrence #NFL #Whatnot #shorts #BBPulls
```
- `@BackyardBreaks` must be the clickable mention. IG/TT captions also carry #Whatnot and #BBPulls.

## Batch 2026-12-22 (second)
- **bar_tl_self** (`nt_box`, National Treasures box): "if we hit a Trevor here, we go electric" → Micah Parsons, Shaun Alexander → "Ew. Don't
  show that, man… put it away". The card he puts away is never shown to camera, so never name it. Unused: Rod Woodson redemption (87–95 s).

## 2026-12-24: Mahomes Kaboom (`bar_mahomes`): NOT what the user wanted
- **User: "BYB" always means BYB x Trevor Lawrence** (the 10.20.26 stream with Trevor on camera, tracker tab 1029565171), not other card pulls.
- This Mahomes pull was already clipped in Batch 2, and the Trevor green Kaboom ($15,000, no Trevor on camera) in Batch 3.
- Tracker "historical big pulls": Patrick Mahomes Green Kaboom Auto 1/1, $60-100k, Drive 1WOjR8DTYLLSGU0sc9Xg0jh37eZhq15nM (36 s, 1080x1920, hosts on top, card camera below).
- New helper `kreek/byb_stack.py`: squares phone clips for the bar panel (host strip over card strip, card close-up, host close-up). Shots in `kreek/clips/bar_mahomes.stack.json`.
- Cut around the swear at about 24 s. The repeated shout is unclear ("Purdy"?), so it is never captioned.
- Good unused pull: Shohei Ohtani 1/1 auto, $80,000 (Drive 191FNkcUMFqxBBVTyf0uZgKayWhkV-1VH, big reaction, burned-in text to crop out). Wemby, LeBron logoman and Knueppel hit the Drive quota that day.

## 2026-12-24: Trevor "goated pen" (`bar_tl_pen`)
- pen.mp4: "some hobby players have no respect" → "you have a goated pen" → "you know who told me that once?" → Peyton Manning. First time in the bar style;
  the moment was `tl_sig` in November. The Anthony Richardson joke is left out (12.3-20.6 s).
- Trevor moments never used in the bar style: Rogers Realm (rogers.mp4), Rod Woodson redemption (nt_box 87-95 s), Trevor walks in.
