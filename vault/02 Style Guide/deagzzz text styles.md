---
tags: [style, captions, text, deagzzz]
date: 2026-12-07
---
# deagzzz text styles (user training, 2026-12-07)

Back to [[START HERE]] · [[Bar style]] · [[Speed Edit text system]]

The user gave the 11 text styles of @deagzzzshorts (IShowSpeed shorts editor), measured from his 1440x1920 frames:
- the spec, verbatim: [[deagzzz text styles spec]];
- the reference sheet, `vault/assets/deagzzz_text_styles_ref.png`. Each row has the style on its own words (left) and
  on "GAYLORD JORHO" (right).

## Where it lives
- `src/dz/styles.json`: the 11 styles, parsed unchanged from the spec. **Do not re-tune the numbers.**
- `src/dz/DzText.tsx`: an SVG renderer for one caption.
  - **Layer order:** back shadows, glows, under-fill shadow, strokes, gradient fill, in-place turbulence and bevel, finish.
  - **Animation entries:** word_fade, typewriter, pop_scale, ending_slam, fade. Then life scale and slow float, then exit fade.
  - **Colour slots:** line0/line1, accent, slot_a/slot_b split, tricolor flag word, punct.
  - **Scale:** spec px x 0.75 for the 1080-wide frame.
- `DZ-Test` comp (`src/dz/DzTest.tsx`): the reference rows next to DzText on the same words.
  - Proof still, 2026-12-07: shapes, colours, splits and shadows match.
  - Two settings were matched by eye on that proof. Deep Glow radius is used as the Gaussian sigma. "normal" turbulence (aura, gold sweep) is mixed at half strength.
- Use in a clip: bar cfg `"text": "dz"` (kreek/bar_build.py), optionally with:
  - `"dz_words": {"WORD": "split_green_red"}`;
  - `"callouts": [[t0, t1, "*CHECKING*", "checking_orange_type"]]` (typed, with keyboard-typing SFX) or `"money_lime"` (pop);
  - `"endcard": {"t": .., "text": "..", "style": "ending_gold_sweep" | "aura_crimson_bevel"}`;
  - `"dz_y"`.

## When to use which (from the spec)
- **Speech captions:** yellow_shine, pink_italic, cyan_italic, white_yellow_accent. Change the colour between captions; bar_build cycles them.
- **Two-colour name or flag joke:** split_green_red, flag_tricolor.
- **Two-line emphasis:** red_stroke_lime.
- ***ASTERISK* actions/realizations:**
  - checking_orange_type: typed in, with the typing SFX;
  - money_lime: pops in;
  - placement: a bit above centre.
- **Ending punchline:** ending_gold_sweep or aura_crimson_bevel. Both slam in with a vertical blur.
- **Font:** Lemon Milk Bold / BoldItalic, ALL CAPS.
- deagzzz runs 1-4 words per caption. Our standing bar rule is still ONE word at a time, so bar_build feeds one word per caption.
