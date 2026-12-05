---
tags: [style, captions, text, speed-edit, deagzzz]
date: 2026-12-05
---
# Speed Edit text system (exact copy of the a7 caption system)

Back to [[START HERE]] · [[AE full-frame style]]

User (2026-12-05): an exact copy of the caption/text system from github.com/revwhoprick1-ship-it/me-editing
(branch `claude/charming-gates-tzhexl`, commit 853e836), plus the "Speed Edit TEXT STYLE GUIDE" and 4 preset sheets
(vipfx / se / poori / fonts). **Copy it, don't recreate it. Never "improve", re-tune or swap fonts (no Baloo).**

## What was copied (unchanged)
- `src/xs/textStyle.tsx`, `src/xs/pooriMath.ts`: byte-identical. They hold every preset (poori_text*, vipfx_text*, se_text1–5),
  glow (edgeglow2 / deepglow2 / se_deepglow), bevel, stroke, the 135° stripe shine, word fonts and `xsFontFaces`.
- `src/xs/XSCaptions.tsx`: verbatim line ranges of XSF.tsx: the font loader (`useFonts`), types, `floatXYR`, `popScale`, `capTop`,
  **`presetEnter`**, **`Captions`** and **`Action`** (the typed `*ACTION*` popups). Only an export line was added.
- `public/fonts/`:
  - from the repo: LEMON MILK (lemonmilk/), Rubik, Luckiest Guy, Montserrat var (normal + italic);
  - from Google Fonts (gitignored in the repo): `Poppins-ExtraBoldItalic.ttf`, `Poppins-BlackItalic.ttf` and `Baloo2.ttf`.
    Baloo2 is only there so the loader resolves; never use it.
- `tools/xs/xs_caps.py`: build_xsf.py lines 240–296 + 674–690, verbatim inside `build_caps(P, segs, FPS)`.
  It turns words into caption events: `clean`, multi-word `COLORS`, `LINE_CHARS`, `MAX_WORDS`, `BREAK_BEFORE`, a balanced
  2-line split, the `CAP_PRESETS` cycle (a different preset per caption) and `CAP_OVERRIDES`.
- `tools/xs/a7_caption_settings.py`: a7.py's `COLORS`, `LINE_CHARS=18`, `MAX_WORDS=5`, `BREAK_BEFORE`, `CAP_Y=850`,
  `CAP_STYLE=dict(preset='vipfx_text', size=76, font='montserrat')`, the 23-entry `CAP_PRESETS`, and `CAP_OVERRIDES`
  (LEMON MILK lines 3.35–4.40, 12.40–13.05, 19.80–22.00; Emma pink/cyan quoted lines).
- `vendor/me-editing/tools/xs/`: the full original build_xsf.py and projects/a7.py, for reference.

## Proof (2026-12-05)
- `XS-CapTest` (src/xs/CapTest.tsx) uses 5 a7 lines through `build_caps`, with presets
  vipfx_text_popup, se_text1, poori_text_shine, vipfx_text_money, se_text3, at 1080×1920 60 fps.
- It was rendered from this repo and from the cloned reference repo (the same comp mounted on the original XSF.tsx).
  Ten stills, cropped to 3:4 (rows 240–1680 = 1080×1440), are **pixel-identical (max diff 0)**.

## Global caption rules (from the style guide)
- **Frame:** 1080×1920, 60 fps, final crop 3:4 (rows 240–1680). Captions centred, y = 850.
- **Size and length:** 76 px Montserrat ExtraBold base; ~18 chars per line; ≤ 5–6 words; 1–2 lines.
- **Word timing:** words appear on their spoken frame (0.10 s fade, 93→100 % scale). Then the preset's own entrance
  (`presetEnter`) runs on the whole caption, with a ±2 px / ±0.28° float and a fade out.
  Captions before 1 s get no entrance.
- **Presets:** every caption gets a different one (cycle `CAP_PRESETS`); 3 lines switch to LEMON MILK (`CAP_OVERRIDES` font).
- **Colours:** white words stay white; untagged words take the preset colour.
  Key-word tokens: `yellow`, `green`, `red`, `red_outline`, `cyan`, `pink`, `orange`, plus `:italic`, `:poppins`,
  `:poppinsblack`, `:montblack`, `:lemon`.
- **Action popups:** Poppins ExtraBold Italic, 60–70 px, typed on (`anim='type'`), at the top (TOPY 330) or under the ending emoji.

## Using it
- In Python, build `caps` with `xs_caps.build_caps(P, segs, 60)` and set `P` from `a7_caption_settings`.
  Swap `COLORS` / `BREAK_BEFORE` per clip.
- In TSX, `<Captions d={{fps, caps, ev, capY: 850, capStyle: CAP_STYLE}} />` inside a `useFonts()` gate.
  Action popups go in `<Sequence from={e.f0}><Action e={e} d={d} /></Sequence>`.
- Not copied yet: the rest of XSF (camera FX, CCs, flashes, transitions). The missing packs (SE sfx, vipfx snow, the a7
  song, the YuNet model) are not in the repo.
