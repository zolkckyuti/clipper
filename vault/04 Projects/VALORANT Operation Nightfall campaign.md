---
tags: [project, campaign, valorant, fade, clipinfluence]
date: 2026-12-11
---
# VALORANT OPERATION NIGHTFALL, Phase 1 (Clip Influence, Content Rewards)

Back to [[START HERE]] · style: [[Bar style]] + [[deagzzz text styles]]

- **Campaign:** contentrewards.com/c/campaigns/1926b9eb-…, $1.80 per 1K verified views. TikTok / IG Reels / YT Shorts.
- **Docs:** guidelines 1uExgwtSBop5aetJ9EonphFlT6dT2NxX9EuO1lzijALg and clip examples 1ABDb0K-rHwcm1pF97fz86uLoOcpsTlUb0fHiZ1gPdsw.
  **The asset folders are confidential: never share their links.**
- **Rules:**
  - **Format:** 9:16, at least 15 s, with an on-screen hook ("super").
  - **Focus:** Fade, OPERATION NIGHTFALL or the trailer. Fade may be named; other agents must not be.
  - **Accuracy:** no speculation presented as canon, no leaks.
  - **Footage:** approved only (the Content Library, the trailer assets, relevant Fade assets).
  - **Music:** the approved soundtrack or trending audio.
  - **Hashtags:** #valorant plus #valorantoperationnightfall #fadevalorant; no #ad.
  - **Captions:** written like a fan.
  - **Posting:** Phase 1 window Dec 10–16, 2026, views counted until Dec 17. Posts stay public for 30 days.
  - **Audience:** at least 30 % US and at least 0.20 % engagement.
  - **Pages:** **no dedicated pages.** Use grown theme pages (VALORANT, FPS, gaming, edits, lore, esports, gaming clips)
    with 2,500+ followers, or get an admin's OK in the Whop support chat. The page may never carry gore, porn or violent content.
- **Downloads:** the Drive files are restricted, so the anonymous download was BLOCKED. The user uploaded the files as zips.
  - Trailer: 1920x1080, 67.5 s.
  - Vertical short: 1080x1920, 57.8 s, with burned-in subtitles.
  - Three splices and one highlight: 1920x804.
  - Fade teaser: 1080x1920, 16 s.
  - All of it is mostly music. Lines: "You may have lost a brother, but I've lost thousands of brothers" (short 29–34),
    "It's time" (20.2), "She's here" (52.1).
  - Dates on the cards: Jan 22 in person in select cities, Jan 23 online watch parties and creator co-streams,
    Jan 24 on YouTube; the short says JANUARY 2027.
- **Streamer reactions:** the user allows them, but the rules are unclear: ask a Clip Influence admin first.
  The only Twitch clip found (sinatraa "NIGHTFALL TRAILER") is just the TGA broadcast, with no visible reaction.
- **Clips (2026-12-11):**
  - **val_fade** (short 28.9–46.4, the "thousands of brothers" line → Fade's new look, *OPERATION NIGHTFALL* end);
  - **val_missed** (eyes → nightmares → "She's here" → the JANUARY 2027 card).
  - Both use the bar layout, QUALITY 0.4 and no added music.
  - Punch-ins stay at 1.15× or less because the 1080-wide source goes soft.
- **Full 9:16 versions (2026-12-11):** val_fade_full and val_missed_full use `"full": true` in the bar block. The user then
  went back to the bar layout, because other clippers already post full 9:16.
- **Batch 2 (2026-12-11, bar layout, from the 1080p trailer instead of the burned-in-subtitle short):**
  - **val_arcane:** opens on "It's time." with the rifle firing. The Riot Games and Fortiche logos land at about 67 %, with the
    callout *THE ARCANE STUDIO* (Fortiche made Arcane; their logo opens the trailer).
  - **val_dates:** opens on "She's here.", then the Jan 22 / 23 / 24 cards and the key art. Hook: "3 dates every Fade main
    needs to know".
  - **val_fight:** the 20.4–29.3 action run plus fight, revolver, rifle and stomp shots. Hook: "does NOT slow down for 15 seconds".
  - **val_helmet:** a composite source, `footage/val/src/helmet_mix.mkv`. It joins the vertical Fade teaser (square crops,
    y 420 for the face and y 200 for the portrait) with trailer shots cropped per shot, and the bar block lists its cuts by hand.
  - **Trailer words** (`footage/val/src/trailer.words.json`): "It's time." 20.44–21.54, the "brothers" line 29.95–34.04,
    "She's here." 51.68–52.78. Cut only outside those spans.
  - **Square framing per trailer shot:** Fade in the alley (21.4) and in the sun (36.0) at cx 750, Fade's glare (45.3) at 780,
    the purple eyes (51.6) at 620, the key art (60.7+) at 1150. The NIGHTFALL title shots (46–52) and the "ONE WEEKEND" card are
    wider than the square, so leave them out.
- **Batch 3 (2026-12-12):** val_brothers ("thousands of brothers" cold open), val_ult (Fade's ultimate is called Nightfall).
- **Batch 4 (2026-12-13), user: "prioritize virality, engagement, stay-to-watch, ADHD but not overstimulating":**
  - **Montage builder:** `kreek/val_montage.py`. It cuts many 0.3–0.6 s square shots over ONE continuous official audio range,
    so the music never jumps.
  - **val_pause:** Fade close-ups over the teaser music, with 3 hidden frames of the teaser portrait (Fade looking into the camera)
    at 6.1 s. Hook: "Pause at the EXACT right moment… Fade will be staring at YOU". End card: *DID YOU CATCH IT?*
    Built for rewatches and comments.
  - **val_hype:** action cuts over trailer audio 36.0–53.9, ending on the synced "She's here." shot. Hook: "the last 2 seconds gave
    me chills".
- **Batch 5 (2026-12-14):** val_rate ("rate it 1-10", teaser music) and val_pov ("POV: Fade pulls you into her nightmare", the
  trailer's eerie opening as the music bed). Built with `kreek/val_montage.py`. Never let a montage shot run past 52.87 s:
  the "ONE WEEKEND" card follows, and it crops badly.
