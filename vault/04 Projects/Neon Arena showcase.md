# Neon Arena showcase (Roblox)

User request 2026-12-30: "make a showcase vid for this" + a Drive zip `DuelStory_clips.zip` (id `19dMW-f9DQzjy6iMsCDMaK7tj4oxIP4jW`, 13.5 GB). No written brief.
The game's name comes from the cover files and the sign in the game's lobby. No Roblox page was found by search (2026-12-30), so no link, "free" or "out now" claim is used.

- **Do not download the whole zip** (it fills the disk). Read parts through HTTP ranges: the finished clips (`clips/`, `Covers/`) are the last 1.4 GB, from byte 12121820958.
  Locally in `footage/show/` (not committed). `raw/notes.json` in the zip logs every KO with its time and weapon.
- Builder: `kreek/na_build.py` (full 9:16 like Aero and Knife Rivals, ElevenLabs voice E, pauses shortened to 0.12 s).
- **na_giant**: turning into the Colossus, first / double / triple KO, a 360 headshot, a katana triple KO. acido-iii from its second drop (64.1 s). 143 credits.
- Unused material: 9 weapon skins, 3 crate openings, bomb mode, a team duel, movement runs, night and storm rifts, minigun, mega cannon.
- The opponents have bot-like names, so the clip never says "real players".
- Rendering a full 9:16 clip near 20 s fails when the disk has under about 10 GB free (Chrome caches every frame). Use `kreek/rend_split.sh <name>`: two parts with
  lossless sound, then joined. Never run two `prep_ae.py` at once: they share a temp file and one clip gets the other's picture.
- **na_crazy** (New Year batch 2026-12-31, "just keeps getting CRAZIER"): shotgun, minigun, mega cannon, NIGHT RIFT (`30`), METEOR (`32`), then HAPPY NEW YEAR. funk-do-balkan. 128 credits.
  A "gravity turns off" line was cut from the voice: `07` is named low gravity, but nothing on screen says so.
- **na_skins** (2027-01-01, "do you like SHOOTER games with CRAZY gun skins?"): the skin clips `51` to `59` named one by one, then a real Royal Crate pull (`60`, Galaxy Brain, MYTHIC on screen), HAPPY NEW YEAR over the snowy map (`42`). montagem-alquimia, 278 credits.
- Low disk: Remotion copies all of `public/` into each bundle. Move the other clips' `public/byb3/*_src.mp4` out while rendering and back afterwards; the bundle drops from 4 GB to about 1 GB.
- **na_flow** (2027-01-02, "how FAST can you go in this Roblox game?"): the flow meter read off one run, x1 to x45 in 30 seconds (`65`); other movement from `40` and `41`. tipo-insta-buzeira, 313 credits.
  Full-frame crop centred at .535 so the flow number stays in the picture. Bomb mode (`66`) ends before the defuse, so it has no payoff to tell.
