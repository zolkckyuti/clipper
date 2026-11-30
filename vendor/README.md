# Vendored third-party code

| Folder | Source | Commit | License |
|---|---|---|---|
| `claude-video/` | https://github.com/bradautomates/claude-video | 03ceb42f7fa2c4439aca01752118044baabffb8f (2026-09-25) | MIT (see `claude-video/LICENSE`) |

`claude-video` is the **/watch** skill: give it a video URL or local file and it returns timestamped frames plus a transcript
(native captions first, then local WhisperX or Groq/OpenAI Whisper; with a `GEMINI_API_KEY`, Google's video model watches it instead).

The skill itself is also installed for this repo's Claude Code sessions at `.claude/skills/watch/` (a copy of `claude-video/skills/watch/`).
To update: re-clone the upstream repo and replace both folders.
