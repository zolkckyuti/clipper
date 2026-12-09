---
tags: [project, campaign, bungie, marathon, gaming]
date: 2026-12-05
---
# Bungie — Marathon: Symbiosis [Phase 1 · Pre-launch] (Content Rewards)

Back to [[START HERE]] · template `src/byb/PodClip.tsx` with `wide: true`

- Campaign: contentrewards.com/c/campaigns/e2b071b6-96a0-4fa8-8f9a-23df436d9016. $2 per 1K views, TikTok / IG / YouTube.
  The full brief sits behind "join". The user gave these rules:
  - the caption must include **#BungiePartner**;
  - **never** say "free now", "free this week" or "permanently free";
  - at least 40 % of the audience is Tier 1 (US, UK, CA, AU, NZ, IE);
  - where nobody talks (and if allowed), add voice narration.
- Reference sample: Drive 15BGkUzc… ("Bishop Sample Video"). It is the `bishop2` short in a black 9:16 frame, with a small white top caption ("Bishop really pulled up with MAXIMUM aura"), centred 16:9 footage, no voice, loud.
- Assets: Drive folder 1l8xHJwf…
  - 1. Content: the Symbiosis gameplay trailer plus per-feature cuts (Deathmatch, Expedition, weapons and gear, Limbo, zone update);
  - 2. Bishop: 3 shorts plus the shell cinematic;
  - 3. Silhouette: a developer video, with speech;
  - 4. the official soundtrack (LP V1/V2 WAVs).
- Facts usable in narration (from the trailer cards and the Silhouette developer video):
  - Perimeter **zone update**: an expanded playable zone, with Burrows and Reservoir.
  - **Expedition**: a new co-op PvE roguelite, with flash boosts and escalating challenges.
  - **Limbo**: a social space with a firing range.
  - **Bishop**: a new shell.
  - **New weapons and gear**: Maverick, throwing knife, hack grenade, V17 flamethrower.
  - **Deathmatch**: a beta PvP mode.
  - The trailer's closing cards: "Tau Ceti is evolving… Symbiosis… **Evolution begins 8 Dec 2026**".
  - **Silhouette**: a female assassin shell series with the same abilities as the Void assassin (smoke dive, cloak); a different look, voice and personality.
  - Marathon itself has already launched; Symbiosis is the update.
- Clips (2026-12-05), each narrated by ElevenLabs "Alex" (`tZEvztCqUteWskYtEb5e`, eleven_v4, one take each; `kreek/tyr_vo.py` places and ducks it), with captions from the narration:
  - **mar_bishop**: shell cinematic highlights, avoiding the `bishop2` edit the sample already uses;
  - **mar_exped**: the Expedition mode;
  - **mar_symb**: every Symbiosis feature card in order.
- Layout: PodClip `wide` keeps the trailer's text cards whole. The 16:9 footage runs full width at y=640, over a blurred copy of itself, with a two-line title on top and captions below.
- **v2 (2026-12-05), after the user's note** "too much deadspace in voiceovers… make it under 20s… high quality, good hooks, high retention, high engagement":
  - **Narration first:** one continuous take per clip with no pauses. Each phrase gets a shot of its length, placed at the voice's own timing (`tyr_vo.py` targets = 0.1 + each line's first word). The VO stays loud over the trailer audio.
  - **Hook:** the strongest visual plus a punchy first line ("Bungie just revealed a new shell… this entrance is insane").
  - **Panel:** `wide_h` makes the 16:9 panel taller (820 for cinematics; 680–760 where title cards must stay readable). Punch-ins and one-colour flashes sit on the key words.
  - **Close:** each clip ends on a question for comments.
  - **Results:** mar2_bishop 13.7 s, mar2_exped 13.6 s, mar2_symb 19.2 s. Silence under 0.1 s windows is ≤ 6 % in each.
  - **Pieces from two sources:** a piece may name its own source in prep (`{"src": …}`), as the Expedition clip does for the trailer's Dec 8 card.

## Phase 2: Open Play Week (2026-12-09, creator kit by virality.gg / Acrune)
- **Kit:** Drive 1_HZ4sImHe9Qe5VtD1X_Kh7gFzfPkaRo1 ("0. START HERE" doc).
  - 1. Official trailer;
  - 2. Runner showcases;
  - 3. 34 feature clips: Bungie dev interviews over gameplay, with speech;
  - 4. 15 gameplay B-roll clips, no speech;
  - 5. Approved music: the Marathon OST WAVs, the ONLY music allowed;
  - 6. Example (the Bishop clip).
- **Rules:**
  - real gameplay plus on-screen text in the first 3 s, with no loading screens or dead air;
  - correct dates, features and modes;
  - **end every clip with the on-screen line "Download and play Marathon for free until December 15"**;
  - #BungiePartner in every caption, never #ad;
  - original audio or approved Marathon music only, no trending audio (so no swoosh or boom SFX);
  - kit and official footage only;
  - never say "coming soon", "launching December 8", "free next week", "free forever" or "permanently free";
  - show squad moments, clutch plays, Expedition PvE or 3v3 Deathmatch; Crew Up can be mentioned;
  - at least 40 % Tier 1 audience and at least 0.5 % engagement;
  - over 1K views needs demo verification (Acrune Discord ticket).
- **Payout:** $2 per 1K views, up to $350 per post.
- **Template:** BarClip `foot` + `foot_t` (the closing line from that time) and `cut_sfx: 0`.
- **Clips:**
  - **m3_squad** (Gameplay 02: squad takes down a boss, game audio, *SQUAD UP* / *BOSS DOWN*);
  - **m3_knife** (Feature 20: dev on the throwing knife, "won't one-shot purple shields… if you miss, you can go pick it up").
