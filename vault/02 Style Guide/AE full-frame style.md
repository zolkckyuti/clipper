---
tags: [style, ae, fullframe, byb]
date: 2026-12-04
---
# AE full-frame style (After-Effects-grade, full 9:16)

Back to [[START HERE]] · first used on [[Backyard Breaks campaign]] (cade, warriors)

User (2026-12-04): "Lets try a new editing style, can you look for full 9:16 shorts, and also look at videos edited using Adobe after
effects? make Backyard Breaks clips using them. (… research about adobe after effects, what effects they use to make the highest
quality, non slop clips)".

## Research (what it was based on)
- Web: most "AE for Reels" material is course or template marketing (Skillshare, EarnEdits — pages 403 from the cloud box, Recapio
  closed on 2026-12-01). The concrete, reproducible pieces that held up:
  - Adobe help: turn on motion blur (comp switch + per layer) for anything that moves; ease every keyframe (Keyframe Assistant →
    Easy Ease, then shape the speed graph); speed ramps via time remapping with eased keyframes.
  - AEJuice zoom-blur transition: an adjustment layer about 20 f centred on the cut, Gaussian blur 0 → ~60 at the cut, scale
    100 → ~250 %, eased.
  - Common specs: 1080×1920, 60 fps for high-motion edits.
- `vendor/video-shotcraft` recipe cards (exact numbers):
  - crash-zoom-punch: 6 f ease-in to ~2.5×, 3–4 % pre-pullback, 3–6 % overshoot, or a 14 px·e^(−t/1.8 f) shake; motion blur only on the fast push.
  - speed-ramp-freeze: freeze ≥ 45 f, clean "pause" signal (shutter flash).
  - blur-slide text: y 0.38 em + blur 18 → 0 + opacity on one quint-out curve, 4 f word stagger.
- Their aesthetic rules are the anti-slop checklist:
  - R1: hold key info ≥ 1 s.
  - R2: speed comes from acceleration, never linear motion.
  - R3: when unsure, slower.
  - R4: ≤ 3 full-frame hits per video; no per-beat screen pumping.
  - Q3: no handheld shake.
  - Q4: one glint/sheen per hero, clipped to its rounded edge.
  - Q5: one hero in the opening.
  - Q11: text ≥ 56 px effective.
  - S4: sound matches the action.
  - P4: each technique is the hero only once.

## What "non slop" means here (our rules)
1. **Full 9:16:** footage covers the frame — no panel, no blurred backdrop.
   - A horizontal multi-cam source is reframed one camera at a time with camera cuts.
   - Never show an edge: the camera is clamped to the source.
2. **Every move eased** (quint in-out, 0.6 s). A slow creep of up to 3 % while holding, so the frame never feels dead.
3. **Real motion blur:** sub-frame samples over a 180° shutter, but only when the frame actually moves (displacement-adaptive, ≤ 8 samples). Static frames stay crisp.
4. **One crash zoom per clip,** into the hero card. Then a **freeze frame** (≥ 1.3 s) with:
   - the rest of the frame dimmed;
   - a thin outline;
   - one warm glow and one sheen sweep, clipped to the card;
   - the price counting up in serif numerals, then held ≥ 1 s;
   - one white flash (2 f) and one light leak.
   That makes 3 full-frame hits in total.
5. **Text:**
   - Blur-slide reveals.
   - Inter 800 for the caps line, Instrument Serif italic for the editorial line.
   - One accent colour (#F2C14E).
   - Soft shadow, **no thick stroke** (the stroke is the CapCut look).
   - The title demotes to a small label after the hook.
   - Captions sit below the action (y ≈ 1420) so they never cover the card.
6. **Cuts** get a zoom blur or a directional whip blur (±0.13 s). Hard cuts between cameras are fine.
7. **Finish:** warm grade (prep), contrast and saturation +5 %, vignette, 7 % film grain.
   - Tracked blur masks over stream chat and UI (also hides viewers' swearing in Whatnot chat).
8. **Sound:**
   - Hosts' real audio first.
   - Music 15 dB under (music_gain.py).
   - Riser into the reveal, impact on the freeze, register on the price, whoosh on moves and cuts.
   - No meme sfx in this style.

## Pipeline
- Config `kreek/clips/<name>.ae.json`:
  - pieces in SOURCE time: `clip` / `slow` / `freeze`;
  - word files, `fix` + `merge` (phrase fixes, e.g. "man is the station" → "manifestation");
  - the `ae` block in OUTPUT time: `cam` [t, cx, cy, zoom, cut|ease|crash], `cut_fx`, `title`, `spot`, `price`, `flash`, `leak`, `blur`, `end`, `music`, `sfx`.
- `python3 kreek/prep_ae.py kreek/clips/<name>.ae.json` does the following:
  - bakes all time remapping into `public/byb3/<name>_src.mp4` (60 fps CFR, warm grade);
  - writes `src/byb/ae/<name>.json`;
  - prints the output-time table to author the `ae` block.
  - Then run `music_gain.py`. Re-run it after every prep, because prep rewrites the props.
- Template `src/byb/AEClip.tsx` (comps `AE-<name>`); render with `kreek/render_ae.sh <name>…` → `renders/ae_<name>_1080p60.mp4`.

## Gotchas
- An `interpolate` flash with left clamp leaks its first value before the hit. Always start a hit curve at 0 (`[t − ε, t, …]`). It
  made the whole opening look hazy once.
- Whisper merges or mangles shouted words ("Chad" = chat). Use `fix` for single words and `merge` for phrases, never `fix` for common
  words like "is" or "the".
- Multi-cam stream layouts:
  - when hosts stand up, their heads leave the source frame; use host cam only while faces are in it;
  - zoom 1 already shows the full source height.
