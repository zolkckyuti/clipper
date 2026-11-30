# Vendored third-party code

| Folder | Source | Commit | License |
|---|---|---|---|
| `claude-video/` | https://github.com/bradautomates/claude-video | 03ceb42f7fa2c4439aca01752118044baabffb8f (2026-09-25) | MIT (see `claude-video/LICENSE`) |
| `../.claude/skills/paper-lookup/` | https://github.com/K-Dense-AI/scientific-agent-skills (`skills/paper-lookup` only) | 4c84072e38c381581b8217a314211d24cc20a4d3 (2026-11-30) | MIT (see `LICENSE.md` in the skill folder) |

`claude-video` is the **/watch** skill: give it a video URL or local file and it returns timestamped frames plus a transcript
(native captions first, then local WhisperX or Groq/OpenAI Whisper; with a `GEMINI_API_KEY`, Google's video model watches it instead).

The skill itself is also installed for this repo's Claude Code sessions at `.claude/skills/watch/` (a copy of `claude-video/skills/watch/`).
To update: re-clone the upstream repo and replace both folders.

`paper-lookup` searches 18 scholarly APIs (PubMed, arXiv, OpenAlex, Crossref, Semantic Scholar, Unpaywall, …) without API keys; used to
fact-check the science in "Inside the Impossible" scripts. Only this one skill was taken from the 177-skill repo; it lives directly in
`.claude/skills/paper-lookup/` (no separate vendor copy). To update: re-clone upstream and replace that folder.
