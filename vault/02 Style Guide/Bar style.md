---
tags: [style, standing-rules, reference]
date: 2026-12-05
---
# Bar style (the user's reference, standing rules for all clips)

Back to [[START HERE]] · template `src/bar/BarClip.tsx` (comps `Bar-<name>`)

The user's rules, 2026-12-05, for every clip in every campaign ("always remember this, instill this in your mind"):

1. **Don't create elements.** Take everything from the user's assets and the repo: fonts in `public/fonts`, the copied
   Speed Edit text system (`src/xs/*`), Apple emoji in `public/emoji-ios`, sfx in `public/sfx*` and `public/res`, music
   in `public/tl/music`, cutouts, pack overlays and colour grades, and official brand logos.
   - Banned because they read as AI indicators and lower views: animated slanted or rounded rectangles, pills
     (the old red "GET POPDARTS FOR CHRISTMAS" pill), white tag cards ("Chief Gifting Officer 🎁"), and home-made
     wordmarks ("POPDARTS" with an arrow, "@BACKYARDBREAKS").
   - A logo only goes in when that campaign's brief asks for it (Aspire). Text that a brief requires goes in as plain text.
2. **Hooks open a question.** The viewer should form a question that only the full clip answers.
   - Reference: "20,000$ Card Loses Value / because of this brutal mistake💀" makes the viewer ask "what was the mistake?"
   - Don't give away the payoff in the hook.
3. **Layout, measured on the reference** (Drive 1smgKrxVFJmK8E6v1nrOLqXT4MfjxKUVY, a BYB Trevor Lawrence short, 15 s, 1080x1920 60 fps):
   - **Bars:** black bars top and bottom.
   - **Video:** a 1080x1080 panel at y 420–1500, cropped to the subject.
   - **Hook:** two centred white lines (Montserrat ExtraBold, about 50 px) at y 286–384, just above the video. It ends with an Apple emoji (💀) and is static for the whole clip.
   - **Subtitles:** one word at a time, centred at about y 955 (the middle of the video). They alternate white, yellow, green and cyan.
   - **Effects:**
     - punch-in zooms, and zoom/motion-blur transitions on cuts;
     - one-beat full-frame colour tints (yellow);
     - a cutout image cutaway (NBA legends on "players") that comes from the editor's assets.
4. **CC every clip (2026-12-06):** grade with a pack CC: PERFECT, QUALITY or GOLD (cfg `"ae_cc": [NAME, mix]`, the
   `.ffx` model in `tools/xs/ae_cc.py`). PERFECT reads best on faces, QUALITY is a milder PERFECT, GOLD washes out skin.
5. **Let the speaker finish before cutting (2026-12-06).** No cut inside a word, no cut while the line is still going.
   `kreek/prep_ae.py` snaps every piece boundary off words (end = word end + 0.12 s, start = word start - 0.06 s, never into
   the neighbouring word) and stops on a mid-sentence end (`kreek/cut_lint.py`; a deliberate interrupt goes in cfg `"cut_ok"`).
   The first batch had cuts 0.05-0.2 s before word ends and several mid-sentence ends: that is what this rule fixes.
6. **Still After Effects style (2026-12-06):** the user means AE-style quality add-ons on top of the 1080x1080 panel, NOT the
   full 9:16 frame (the panel layout stays). Choose whichever CC (PERFECT, GOLD, QUALITY) looks best for each clip. The AE moves: eased punch-ins with motion blur,
   zoom-blur + swoosh on cuts, one-beat colour flashes. `kreek/bar_build.py` refuses a clip without punch-ins plus flashes or cuts.
7. Keep the earlier campaign rules: under 20 s, no dead space, a strong first second, and each campaign brief.

## How the template does it
- **Media:** `kreek/prep_ae.py` bakes the pieces and words into `public/byb3/<name>_src.mp4`.
- **Data:** `kreek/bar_build.py` turns the cfg's `bar` block plus the prep JSON into `src/bar/<name>.json`.
  - Captions come from the copied `build_caps` (`tools/xs/xs_caps.py`) with `MAX_WORDS = 1`.
  - They render with the copied `Captions` component in the a7 caption font (montserrat, size 76).
  - Words cycle white, yellow, green and cyan, the reference's colours, using XS_DEFAULT's own colour tokens.
- **Render:** `kreek/render_bar.sh <name>` writes `renders/bar_<name>_1080p60.mp4`.

## First batch (2026-12-05), `renders/bar_*_1080p60.mp4`
- Popdarts: `bar_pd_wire` (11.7 s), `bar_pd_uni` (10.1 s), from the ESPN horizontal reel. The raw cams and the vertical
  reel were quota-blocked on Drive again; copying into the user's Drive was denied by the permission check.
- Marathon: `bar_mar_dm` (18.5 s, ElevenLabs Alex narration), `bar_mar_sil` (18.9 s, developer's own voice over the
  gameplay band of Bungie's stacked vertical, cropped below its burned-in subtitles).
- Trevor: `bar_tl_tiger` (18.7 s), `bar_tl_presnap` (16.8 s); 2880x1620 lanczos upscale, faces high, captions at chest (cap_y 1130).
- Aspire: `bar_sp_school` (18.6 s), `bar_sp_brand` (19.8 s), from the 4K windows on disk (pod_c/pod_d moments, new cut and hooks).
  New moments picked but not fetched (Frame.io 403 on a fresh token): first million in one week at 16 (~33:18–33:46),
  classical music rapid-fire (~57:52–58:12).
- Lessons: trailer footage here is letterboxed 2.33:1 (zoom 1.31 to fill the square); 16:9 title cards use zoom 0.5625
  (whole card on black) with `cap_y_at` moving the words under the card; the trailer's own lower-left weapon labels need
  cy 490 / zoom 1.5; transcripts: "%" is stripped by the copied caption cleaner (write "percent"), "Ice Show Speed" → IShowSpeed.
- Prep with the 2880-wide upscale + QUALITY_CC takes ~15 min per clip; renders fail occasionally while a prep runs (rerun).

## Image pop-ups (user rule 2026-12-06)
- Use them often: words with a logo (Google, YouTube, teams, brands) and words that need emphasis (money, famous people,
  objects). The user's 1.3M reference drops a cutout of NBA legends on the word "players".
- Source: `tools/popup_img.py "<search>" <slug> [--pick N]` (Wikimedia Commons, free licences, up to 1600 px; rembg
  isnet-general-use removes the background unless the file already has alpha; credits in `public/pops/CREDITS.txt`) or
  `public/cutouts/`. Always look at the result: the first "$100 bill" hit was a Confederate note.
- Motion (BarClip `popStyle`): in 0.42 s ease-out (from 70 px below, fade, 0.88 scale), out 0.36 s ease-out (rise 55 px,
  fade), held with a slow smooth float (7 px vertical over 2.6 s, 3 px horizontal over 3.7 s), never a shake. Bottom 18 %
  fades out so waist-cut cutouts have no hard edge. Default placement from `pop_words`: centred, top of the panel, 520 px wide,
  1.3 s from the word.

### Batch 3 lessons (2026-12-07)
- kreek/face_cam.py falls back to the previous shot's framing when Haar finds no face (speaker in profile). Check the
  contact sheet; on the Aspire money clip Speed sat at the right edge for 6 s until the cam keys were recentred by hand.
- A cfg "punch" multiplies the shot's *cut* framing, so a punch landing on the same zoom as a face_cam punch moves
  nothing. Alternate push and pull (e.g. x1.2 then x1.0) so each beat is a visible change.
