---
tags: [style, pipeline, all-campaigns]
date: 2026-11-30
---
# One pipeline (VverPaldo + R3born + Jorho, merged 2026-11-30)

Back to [[START HERE]] · rules in detail: [[Viral Shorts playbook]] · history: [[VverPaldo style]], [[Jorho style]] (kept for reference only)

User (2026-11-30): "combine the VverPaldo, R3born and Jorho styles so we just have one pipeline." R3born was never its own style
(it was the HardScope campaign edited in VverPaldo style). The old engines were retired: `viral-short/` (VverPaldo `Guess.tsx` +
plan scripts), `hf/` + `pieces/` (HyperFrames Jorho experiments) and `src/jorho*` (about 50 Jorho comps). They are still in git
history if an old clip ever has to be re-rendered exactly. **Every new clip, for every campaign, goes through this one pipeline.**

## The pipeline (same steps for every campaign)
1. **Get footage**: Twitch VOD windows (`kreek/fetch_hls.py`, `kreek/fetch_audio.sh`), Frame.io / Dropbox / Box / Drive downloads,
   podcast audio + b-roll (`kreek/podcast_broll.py`). Find moments with transcripts (`kreek/vod_grep.py` for long VODs) and the
   platform's own clip lists (Twitch clips GQL: most-viewed moments = proven hooks).
2. **Words**: `kreek/txw.py` (faster-whisper large-v3 word times); check every cut with small.en afterwards.
3. **Config** `kreek/clips/<name>.cfg.json`: segments `[id, a, b]` in source time, top title, highlight words, `v2` look options.
4. **Cuts**: `kreek/finish_cuts.py` snaps every end to a real pause (never cut a speaker mid-word), then fix stray words by hand.
5. **Beats** `kreek/clips/<name>.beats.json` → `kreek/beats.py`: pop-ups, freeze stamp, chip, drop, flashes, sfx anchored to words.
6. **Props**: `kreek/prep_v2.py` cuts the source and writes `src/kreek/v2/<name>.json`; add ViralFX fields (`cta`, `imgpops`,
   `money`, `callout`, `endcta`); `kreek/music_gain.py` (music 15 dB under speech); `kreek/warm.sh` (anti-duplicate warm grade).
7. **Render** one at a time (renders wipe the shared bundle): `kreek/render_trev.sh` (panel), `kreek/render_1080.sh` (stream),
   `kreek/render_contrast.sh` (stream + physique reveal). Contact-sheet check, then send with title + description.

## One look, three layouts (all share `src/kreek/ViralFX.tsx`)
| Layout | Template | Use for |
|---|---|---|
| **Panel** (the Jorho frame) | `src/byb/TrevClip.tsx` → comp `Trev-<name>` | podcasts, card breaks, brand footage, trailers (BYB, Summer Breaks, Dulude, WoW, L3VEL3, R3born-type episodes) |
| **Stream** | `src/kreek/KreekV2.tsx` → `KreekV2-<name>` | streamer facecam + gameplay (Boeshi, KreekCraft, N3on, Dylan) |
| **Contrast** | KreekV2 part A + `src/kreek/BoFit.tsx` part B | "same guy btw" voice → physique reveals |

Shared look (from Jorho's measured frame + VverPaldo's edit):
- Black frame, **short white bold title on top** (1–2 lines, ends in an emoji, key words yellow), footage box under it, brand pill below.
- **One-word captions**, key words coloured (`hl`, green/red `vv`), a word stays until the next one and clears on pauses.
- **Camera (VverPaldo):** reframe onto whoever is talking (`focus` keyframes), slow push-in that restarts on every cut, punch-ins
  (1.1–1.2×) on key words, reaction zooms, cut transitions (zoom-blur / whip / flash), freeze-frame stamp on the peak.
- **Viral layer:** emoji pop-ups with green (good) / red (meme) flash + sfx, money rain, red circle call-out, mid-video comment
  question (`cta`), short follow pill at the end (`endcta`).

## The edit (every clip)
- **3-second rule:** frame 0 = the most visual moment, the best line is heard in the first 3 s, and the title makes them stay.
  If the best line plays over a dull shot, J-cut it over the action.
- **Structure:** cold-open hook → "⏪" rewind into the story → payoff, ideally looping back into the hook. 15–30 s (go over only
  when the full context needs it). Never cut a speaker before they finish.
- **Engagement:** one easy one-word comment question mid-video and the same question in the caption/description; follow ask at the end.
- **Audio:** original audio always clear; music 15 dB under speech; SFX + reaction emojis only where the moment calls for it.
- **Anti-duplicate:** warm grade on every source; different hooks/music/structure when two clips share a moment.
- **Brand rules win:** each campaign's brief (tags, hashtags, required phrases, "no memes", "Ad" label …) overrides the meme layer.
