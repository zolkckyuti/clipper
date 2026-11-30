# Vendored third-party code

| Folder | Source | Commit | License |
|---|---|---|---|
| `../.claude/skills/watch/` | https://github.com/bradautomates/claude-video (`skills/watch` only) | 03ceb42f7fa2c4439aca01752118044baabffb8f (2026-09-25) | MIT (see `LICENSE` in the skill folder) |
| `../.claude/skills/paper-lookup/` | https://github.com/K-Dense-AI/scientific-agent-skills (`skills/paper-lookup` only) | 4c84072e38c381581b8217a314211d24cc20a4d3 (2026-11-30) | MIT (see `LICENSE.md` in the skill folder) |
| `video-shotcraft/` | https://github.com/Vincentwei1021/video-shotcraft (partial) | 28c4648da7ad101cfdce7dd0576d646dca8dc439 (2026-11-29) | Apache-2.0 (see `video-shotcraft/LICENSE`) |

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
