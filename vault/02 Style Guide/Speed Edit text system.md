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

## Packs (user zip, 2026-12-05)
- Placed where the copied tools expect them. These folders are **gitignored**: they're paid packs, and the container is temporary,
  so re-upload `presets_used.zip` in a new session.
  - `footage/packs/aepack/{GOLD_CC,PERFECT_CC,QUALITY_CC}.ffx`
  - `footage/packs/speededits/{cc.xml,text_anim.xml}`
  - `footage/packs/poori/preset_poori.xml`, plus a copy at `footage/deagzzz/preset_poori.xml` for parse_poori_xml.py
  - `footage/packs/vipfx/texts.xml`
  - `public/xs/vipfx/snow.mp4`: the vipfx snow overlay, 854×480, 10 s, light on black, so screen-blend it
- The pack LEMONMILK-Bold.otf is byte-identical to `public/fonts/lemonmilk/LEMONMILK-Bold.otf`.
- **Grades:** `tools/xs/grades.py` holds the ffmpeg chains from build_xsf.py, copied unchanged:
  deagzzz, poori_cc1 (a7's main CC), poori_cc2, vipfx_cc1/2, se_cc1/2/3 (se_cc3 is a7's desaturated ending).
  - Use one in a clip cfg as `"grade": "poori_cc1"` (kreek/prep_ae.py). The warm trim stays on top.
  - All 8 were tested on Speed and Popdarts frames on 2026-12-05.
- **.ffx CCs (GOLD / PERFECT / QUALITY):** `tools/xs/ae_cc.py` (+ fit_cc.py, whdr_cc.py), copied unchanged.
  OpenCV is installed (`pip install "opencv-python-headless<5"`, 4.14; reinstall it in a fresh container). Use 4.x: OpenCV 5 removed the Haar face cascades that `kreek/face_cam.py` needs. All three CCs run on 4.x too.
  - Still: `python3 tools/xs/ae_cc.py in.png out_dir` writes GOLD_CC.png, PERFECT_CC.png, QUALITY_CC.png and stacks.json.
  - Clip: `python3 tools/xs/ae_cc.py clip [--mix 0.6] src.mp4 start dur out.mp4 GOLD_CC`. It compiles the stack to one ffmpeg
    graph and takes about 7-10x real time at 1080x1920.
  - The clip path builds its masks at the input file's size, so a `pre` arg that crops or scales fails with a size mismatch.
    Crop/scale to an intermediate file first, then grade that with no `pre`.
  - Look on Speed (podcast) and Popdarts frames, 2026-12-05:
    - GOLD: lifted, washed-out film look with a soft glow. Skin goes grey/pale. Risky on dark skin and on low-res sources.
    - PERFECT: the strongest one. Deep blacks, rich warm skin, crisp detail. Best pick for faces.
    - QUALITY: a milder PERFECT with less contrast and a softer look. A safe default.
  - These are numpy/ffmpeg models of Magic Bullet Looks + BCC effects, not After Effects itself, so treat them as close, not exact.
- **Overlay layers:** `src/xs/XSOverlays.tsx`, copied unchanged from XSF.tsx: `Overlay` (snow / meme overlays), `PooriCC`,
  `VipfxCC`, `SeCC` (cc1 black flashing, cc2 cyan, cc3 moody) and `BlackFlash`.
  Mount each in `<Sequence from={e.f0}>` with `e = {kind, f0, f1, src|mode, ...}`, as XSF does.
