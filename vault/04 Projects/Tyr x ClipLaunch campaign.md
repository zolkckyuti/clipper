# Tyr x ClipLaunch campaign

Brief: Notion "Tyr Gameplay Clipping – Full Rules Brief" (ClipLaunch). Game: Tyr by Stoke Games, a free-to-play multiplayer tank
game in Steam Early Access since September 2, 2026. Steam: https://store.steampowered.com/app/2445260/Tyr/

## Rules that matter for every clip
- Footage only from the client asset kit (Drive folder `1ZxKrPaA7lV32xBk7HqQU7DvMfVhIDC5H`, B-Roll subfolder). No trailers, no other clippers' edits.
- Official Tyr logo visible from the first frame to the last, small, not covering gameplay (TrevClip `logo` prop, under the panel).
- End with the on-screen CTA "Check out Tyr on Steam" (`endcta` + `endcta_dur: 2.4`).
- Accurate captions only: read the HUD (enemy count, capture %, "LAST STAND ACTIVE", "SPECTATING") before writing any claim.
  Never invent kills, reactions or mechanics. Do not call the game unreleased; do not say "no purchases at all" (it is F2P, no pay-to-win).
- Music well under game audio (music_gain.py at 15 dB under the game audio).
- Post with promotional disclosure (#ad), likes visible, two-account comment flow:
  account B asks "what game is this?", posting account replies "@username It's Tyr! Steam link in my bio" (or "Search Tyr on Steam"
  if there is no bio link), then pins it. YouTube description must contain the Steam link.
- "Tyr" is pronounced like "tier".

## Getting the footage
Public Drive downloads of the kit hit "Quota exceeded" from the cloud machine (many clippers share it). Working route: copy the file
into the user's own Drive with the Drive connector, set the copy to link-view, download that (100 MB range chunks), transcode to a
1080p proxy. The user approved copies in their Drive on 2026-12-03 (copies are titled "Tyr B-Roll - <tank> on <map>.mp4").

## B-roll notes (what is in each file)
- VTOL on Fields (248 s): tank→jet transform 0:26–0:31 and 3:38–3:41; jet flight/roll 1:44–1:51; scoped fight 2:00–2:10;
  player disabled at 3:42 then spectating ally "Zephyr"; base capture 93% and VICTORY at 4:07. Enemy count 5 vs 1 at the end.
- Tricera on Scorch (255 s): last stand 4 vs 1 from ~3:43; last enemy (purple tank) HP 1361 → 273 → 0 around 4:09–4:10; VICTORY 4:14.
- Kestrel on Fields (229 s): point-blank duel 3:21–3:25; 187 dmg hit with sparks 3:02; blue beam ability 3:35; kill 3:41.5 (2 → 1 enemies);
  VICTORY 3:47.
- Ikarus on Fields (195 s), Phantom on Ravine: copied but not used yet.

## Clips made
See Titles used (2026-12-03): tyr_jet, tyr_win, tyr_last, tyr_duel (configs in kreek/clips/).

## Narrator voiceover (2026-12-03, user: "add narrator voiceover to all 4")
- The brief allows voiceover (it gives the pronunciation rule) and says nothing about AI voices either way. Narration must only
  describe what is on screen, never first-person reactions ("Do not invent reactions"). Turn on the platform AI-content label.
- ElevenLabs, workspace voice "Alex" `tZEvztCqUteWskYtEb5e`, eleven_v4, 1 take per clip (~150–220 credits each). Spell the game
  "Tier" in the script; `kreek/tyr_vo.py` places each line at a set time, ducks the game audio under the voice, and turns the
  narration into one-word captions with "Tier" shown as "Tyr". Re-runs are safe (the clean game audio is kept in .work/tyr/vo/).
- Scripts: jet "This is a tank. Watch. / Yeah... it's a jet now. / And it switches back and forth, mid-match. / This is the VTOL in
  Tier. / Tank or jet? Check out Tier on Steam." · win "Five versus one. Last stand. / One Atlas left... and the base is at
  ninety-three percent. / Almost there... / Victory." · last "The last enemy tank in this match... / Four versus one. Last stand. /
  The Tricera goes hunting. / Lined up... / Gone. Zero left. / Check out Tier on Steam." · duel "This is way too close. / One
  eighty-seven damage, point blank. / Taking hits... lining up the shot... / Got him. One left."
