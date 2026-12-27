# Session rules

- **Caveman mode always on (user, 2026-12-01).** Follow `.claude/skills/caveman/SKILL.md` for every reply in every session:
  terse, answer first, no filler, all technical facts kept. Stays on until the user says "stop caveman" or "normal mode".
  Files, commits, docs and vault notes stay in normal prose (skill rule 5 of "When to break the rules").
- New session: read `vault/START HERE.md` first.
- **Clip rules for every clip, every campaign (user, 2026-12-05).** Full detail in `vault/02 Style Guide/Bar style.md`.
  - **No self-made elements.** Use only the user's assets and what is already in the repo (fonts, the copied XS text system,
    emoji-ios, sfx/music, cutouts, pack overlays, official brand logos). Never draw pills, tag cards, rounded or slanted animated
    rectangles, wordmarks or badges: the user says they read as AI-made and cost views.
  - **Hooks open a question.** The top text must make the viewer ask something only the full clip answers
    (reference: "20,000$ Card Loses Value because of this brutal mistake💀" makes you ask "what mistake?").
  - **Layout:** black bars top and bottom, the video as a 1080x1080 panel in the middle, a two-line white hook in the top bar,
    subtitles ONE word at a time over the middle of the video.
  - Brand logos only where that campaign's brief asks for them (Aspire). Campaign-required text (Popdarts "GET POPDARTS FOR
    CHRISTMAS") goes in as plain text in the repo font, never in a pill.
- **More clip rules (user, 2026-12-06).**
  - **Colour grade every clip** with one of the pack CCs: PERFECT, QUALITY or GOLD (`.ffx` model via cfg `"ae_cc"`;
    `kreek/bar_build.py` refuses a clip without one). PERFECT is the strongest on faces; GOLD lifts and washes out, so
    check skin before using it.
  - **Let the speaker finish before cutting.** Never cut inside a word or mid-sentence. `kreek/prep_ae.py` snaps piece
    boundaries off words (`kreek/cut_lint.py`) and stops on a mid-sentence cut; end on the sentence end instead.
  - **After Effects style = quality add-ons, not the full 9:16 frame.** Keep the 1080x1080 panel in the bars; add AE-style
    finishing on top (eased punch-ins with motion blur, zoom-blur cuts, colour flashes, grade, sharpening, other pack effects)
    to raise quality. Pick whichever CC (PERFECT, GOLD or QUALITY) looks best per clip.
- **Posting text for every clip (user, 2026-12-06).** Each delivered clip gets four copyable blocks, in this order and
  with these labels: `Instagram caption:`, `Tiktok caption:`, `YT Title:`, `YT Description:`. Keep them in the clip cfg
  `"post"` block (`ig`, `tt`, `yt_title`, `yt_desc`) and run `kreek/post_text.py` (writes `renders/<name>.post.md`).
  Follow each campaign's tag rules; YT titles are new (log them in vault "Titles used.md").
- **Retention playbook (user, 2026-12-06): read `vault/02 Style Guide/Retention playbook.md` before picking moments.**
  Stakes in the first second (cold open on the most charged line, never a question/intro/name), hook = concrete stake +
  withheld cause, payoff at 55-75 % then end fast, a new picture every 1-2 s, no dead air, emotional moments (money, loss,
  mistake, reveal, reaction) over information. `kreek/bar_build.py` runs a retention lint and stops on failures.
- **Image pop-ups (user, 2026-12-06).** Add more pop-ups: on words that have a logo (Google, YouTube, a team, a brand) or
  that need emphasis (money, a famous person, an object). Use high-quality images with the background removed
  (`tools/popup_img.py "<search>" <slug>`: Wikimedia Commons + rembg into `public/pops/`; check the pick, re-pick with
  `--pick N`), or the repo's `public/cutouts`. Animation: float in and float out, both ease-out; while on screen, only a
  slow smooth float (never shake). Bar cfg `"pop_words": {"WORD": "pops/x.png"}` or `"pops": [[t0, t1, path, x, y, w]]`.
  Also study how the user's reference videos use pop-ups (the 1.3M clip drops an NBA-legends cutout on "players").
- **Reference 2 (user, 2026-12-06): `vault/02 Style Guide/Reference 2 - Aspire 20 dollar paycheck.md`.** Copy its reaction
  layer on every clip: big Apple emoji pops on reaction words (`emoji_words`), red arrow/circle pointers on faces
  (`pointers`), colour tints, tight face punch-ins every 1-2 s, and an end card holding the punchline over snow (`endcard`).
- **deagzzz text styles (user training, 2026-12-07): `vault/02 Style Guide/deagzzz text styles.md`.** The 11 measured
  @deagzzzshorts styles (Lemon Milk) live in `src/dz/styles.json` + `src/dz/DzText.tsx`; use them for captions (bar cfg
  `"text": "dz"`), *ASTERISK* callouts and ending punchlines. Never re-tune the spec numbers.
- **Reference 3 (user training, 2026-12-08): `vault/02 Style Guide/Reference 3 - Ohnepixel split.md`.** A friend's Ohnepixel
  clip, rebuilt as `src/split/SplitClip.tsx` + `kreek/split_build.py` (cfg `"split"` block, `kreek/render_split.sh`).
  **Streamer clips (Ohnepixel, Caedrel, KreekCraft-type facecam streams), user decision 2026-12-08:**
  - **Layout:** the KreekCraft layout (`"layout": "stack"`, 1080x1920): black hook bar with the two-line question hook, facecam
    above the gameplay, thin light divider.
  - **Editing:** the friend's clip on top of our pipeline: deagzzz text on the seam, *ASTERISK* narrator lines (no speech
    captions under them), B&W gameplay freeze with draining hearts, a full-frame face beat, emoji above the seam, fade to black.
    Keep the CC, cut lint, retention lint and posting text.
  - **Captions:** phrases of 1-3 words, not one word at a time.
  - The bar layout stays for the other campaigns.
- **Reference 4 (user training 2026-12-13): `vault/02 Style Guide/Reference 4 - Jynxzi Jonesy bar.md`.** Jynxzi clips now use a hook bar:
  split cfg `"layout": "stackbar"`, `"hook_style": "caps"` (italic uppercase hook + emoji pair), `"build_up": true` (captions and
  callouts build up word by word), big gameplay emojis, full-frame face ending with the punchline callout + 😭💀.
- **Aero and Knife Rivals clips (user 2026-12-27): no black bars, with a voiceover.** Full 9:16 (`"full": True` in `kreek/aero_build.py` / `kreek/kr_build.py`),
  ElevenLabs voice E, one true gameplay story per clip that opens a question. Details in `vault/04 Projects/Aero FPS campaign.md`.
