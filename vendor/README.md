# Vendored third-party code

| Folder | Source | Commit | License |
|---|---|---|---|
| `../.claude/skills/watch/` | https://github.com/bradautomates/claude-video (`skills/watch` only) | 03ceb42f7fa2c4439aca01752118044baabffb8f (2026-09-25) | MIT (see `LICENSE` in the skill folder) |
| `../.claude/skills/paper-lookup/` | https://github.com/K-Dense-AI/scientific-agent-skills (`skills/paper-lookup` only) | 4c84072e38c381581b8217a314211d24cc20a4d3 (2026-11-30) | MIT (see `LICENSE.md` in the skill folder) |
| `video-shotcraft/` | https://github.com/Vincentwei1021/video-shotcraft (partial) | 28c4648da7ad101cfdce7dd0576d646dca8dc439 (2026-11-29) | Apache-2.0 (see `video-shotcraft/LICENSE`) |
| `../.claude/skills/last30days/` | https://github.com/mvanhorn/last30days-skill (`skills/last30days`, demo `assets/` left out) | 2107c767942af0e3b15c387f6ef3509179c5e91d (2026-11-28) | MIT (see `LICENSE` in the skill folder) |

`watch` (from claude-video) is the **/watch** skill: give it a video URL or local file and it returns timestamped frames plus a
transcript (native captions first, then local WhisperX or Groq/OpenAI Whisper; with a `GEMINI_API_KEY`, Google's video model watches
it instead). Only the skill folder is kept, in `.claude/skills/watch/` (the full upstream copy with its tests/CI/docs was removed as
redundant on 2026-11-30). To update: re-clone upstream and replace that folder.

`paper-lookup` searches 18 scholarly APIs (PubMed, arXiv, OpenAlex, Crossref, Semantic Scholar, Unpaywall, …) without API keys; used to
fact-check the science in "Inside the Impossible" scripts. Only this one skill was taken from the 177-skill repo; it lives directly in
`.claude/skills/paper-lookup/` (no separate vendor copy). To update: re-clone upstream and replace that folder.

`video-shotcraft/` is a **reference library, not an installed skill** (its full skill targets SaaS product promos). Kept, at the
upstream paths so the cards' links resolve:
- `references/shots/` — 125 motion "shot recipe cards" (typography, effects/impact, transitions, camera, rhythm, outro …) with
  exact timings/easing; mostly written in Chinese. Use them as a menu of fresh pop-up / text / transition animations for our
  Remotion templates (helps clips not look identical).
- `demos/**.tsx` — the Remotion implementation of each card (code only; images, `_legacy/` and the demo videos were left out).
- `references/music-beat-sync.md`, `sound-design.md`, `sfx-sourcing.md`, `aesthetic-rules.md` — beat-grid cutting, SFX layering,
  visual rules.
- `assets/scripts/sfx-source.py` — searches/downloads Freesound SFX (stdlib only, no API key). Check each sound's license
  (prefer CC0) before using it in a client clip.
Left out: the 31 MB `assets/` (BGM of unclear rights, brand art), `template/`, `gallery/`, `videos/`, `workbench/`.

`last30days` researches what people said about a topic in the last 30 days. Free with no keys: Reddit (with top comments), Hacker
News, GitHub, Polymarket. X / TikTok / YouTube / Instagram need paid keys (ScrapeCreators, xAI, …), not set up. Use it to find
trending angles, hooks and comment questions before clipping (e.g. `/last30days GTA 6`, `/last30days WoW Forever`). When it runs
inside Claude Code the host must pass a JSON plan (`--plan -`, see the skill's LAW 7). Always run with `--no-browser-cookies`.

`caveman` (https://github.com/JuliusBrussee/caveman @ 41d4d9afb04a62a4ced3285326998b44895493b1, `skills/caveman` only, MIT) is installed at
`.claude/skills/caveman/`; `CLAUDE.md` makes it the default reply style for every session.

`me-editing/` + `../src/xs/{textStyle.tsx,pooriMath.ts,XSCaptions.tsx}` + `../tools/xs/{xs_caps.py,a7_caption_settings.py}` +
`../public/fonts/{lemonmilk,luckiestguy,rubik,montserrat-var-*}`: the Speed Edit caption/text system copied unchanged from
https://github.com/revwhoprick1-ship-it/me-editing branch `claude/charming-gates-tzhexl` @ 853e836385a646ed5ffcf0ec9263f8cc70b0a32a
(the repo has no LICENSE file; the user asked for the copy on 2026-12-05). `me-editing/tools/xs/` keeps the full original
build_xsf.py and projects/a7.py for reference. Poppins and Baloo 2 are from Google Fonts (OFL). See vault "02 Style Guide/Speed Edit text system.md".
Also copied unchanged from the same commit: `../tools/xs/{grades.py,ae_cc.py,fit_cc.py,whdr_cc.py,parse_poori_xml.py}` and
`../src/xs/XSOverlays.tsx` (Overlay / PooriCC / VipfxCC / SeCC / BlackFlash). The user's pack files (.ffx CCs, SE cc.xml + text_anim.xml,
poori xml, vipfx xml + snow overlay) live in gitignored `footage/packs/` and `public/xs/vipfx/`.
