---
tags: [project, campaign, nicoiscold, timthetatman]
date: 2026-12-21
---
# NicoIsCold Zoom trolling + TimTheTatman FortniteFP

Back to [[START HERE]]

## NicoIsCold (Content Rewards)
- Rules: only footage from his long-form YouTube videos (Drive folder 1kE9N8bm…: 24/28/33-minute Zoom trolling, slideshow, vegans);
  clear captions; funniest part in the first 2 s; 15–60 s; #NicoIsCold in the caption or "NicoIsCold" on screen; organic views only;
  live 30 days; one clip per moment. The best clipper gets hired full time.
- His own reels (Drive 1qdVlS3e…) stack Zoom over car-game filler: we can't use filler, so the bar layout is used instead.
- The long-forms have burned-in subtitles at the bottom: crop above them (zoom ≥1.12, cy ~470).
- Transcripts: `footage/nico/tx.txt`, `z24/z28/z33.words.json`.
- nico_shot (z24 589–612 s): index card "I don't have any friends right now" → "Is that a shot at me?" (cold open).

## TimTheTatman (Reach, $10K)
- Rules: Dec 18 stream, VOD 2962112970, only 00:39:25–2:13:45; must include First-Person gameplay; #FortniteFP; 50 %+ US/CA/AU/UK/NZ;
  0.2 % engagement; no logos, no other games/IPs, no tags/collabs; music under the stream audio only; submissions close Dec 23 8 PM PT.
- Download windows with `tools/twitch_seg_window.py` (yt-dlp --download-sections returns an empty file on this VOD).
  Audio of the whole window: `footage/tim/aud.mp4` (VOD 2365 s = 0), transcript `footage/tim/tx.txt`.
- Facecam on the 1080p stream: x 0–475, y 405–670 → split cfg `"face": [0, 405, 475, 265]`. Layout = Jynxzi stackbar (Reference 4).
- tim_styled (window c, VOD 5120–5167 s): squad wipe, "good redemption", "styled on by a 40 year old".
- Other moments: infinite toy car (~97 s, already in a reference short), "Tim, you just killed my brother" (~2535 s), win streak (~3210 s).

## deagzzz style study (2026-12-21, Drive 1sk9rD4b…)
- Full 9:16 face crops, cuts every 0.5–1 s, build-up phrase captions with the key word coloured, *ASTERISK* callouts, red ??? marks,
  full-frame colour tints and a B&W beat on the key reaction. Pipeline additions: BarClip `"bw": [[t0, t1]]` and bar build-up
  `"accent": [words]` (white_yellow_accent with the key word in yellow).

## Batch 2026-12-22 (second)
- **tim_level33** (VOD 2962112970, about 2:11–2:12): cold open "I'm knocked, boys", the fight, "All dead", then #1 Infinite Royale and the
  counter going from 33 to 34. The loud "you just killed my brother" moment is in the lobby (no first-person gameplay), so it can't be used.
- **nico_grandpa** ("33 Minutes of the Craziest Zoom Trolling", 5:48–7:06): the muted grandpa in the photography class, then
  "I'm just paid to take care of him". This part of the video has no burned-in subtitles.
- **Nico footage folder:** https://drive.google.com/drive/folders/1kE9N8bmKCkl3qujrOvSNXj6ivUkrOeR4 (24 min, 28 min, 33 min, vegans, slideshow).
- Unused in the 33-minute video: the one-eye camera joke (4:01), "one party consent state" (7:22), the speed-dating class (from 8:30).
