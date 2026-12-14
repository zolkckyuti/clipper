---
tags: [workflow, setup]
---
# Environment notes (cloud session gotchas)

Back to [[START HERE]]

- **Network access must be "Full"** in the cloud environment settings, or Google Drive / Hugging Face / YouTube are blocked. The setting applies when a session starts.
- **YouTube:** search, hashtag feeds, thumbnails (`i.ytimg.com/vi/<id>/maxres1.jpg` etc. = frames at 25/50/75 %) and storyboards work (`yt-dlp --extractor-args "youtube:player_client=mweb" -f sb0`). **Video and audio downloads are blocked** ("Sign in to confirm you're not a bot").
- **Chrome for Remotion:** use the preinstalled one: `--browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell` (Remotion's own download host is blocked).
- **Fonts:** load from `public/` with `@remotion/fonts`. `@remotion/google-fonts` fails (cert error through the proxy).
- **whisper.cpp model download** via `@remotion/install-whisper-cpp` writes a 0-byte file here; fetch the model with curl from huggingface instead (see `scripts/transcribe.mjs`). Preferred now: `scripts/transcribe_words.py` (faster-whisper large-v3, `pip install faster-whisper`).
- **faster-whisper + PyAV mismatch**: the script decodes audio with ffmpeg itself to avoid it.
- First `git push` failed with 403 until GitHub was reconnected (claude.ai/connect-github).
- **Disk (2026-12-14):** renders older than Dec 10 (all delivered) and the Dec 4–7 prepped sources were deleted to free space. They can be regenerated from the cfgs and footage.
- **Seamless music loops (2026-12-14):** `tools/audio_loop.py <in> <out.wav> <seconds> [min_body | A B]`.
  - It plays the intro once, repeats the body [A, B), then plays the real outro once, with equal-power crossfades.
  - The automatic search matches chroma, MFCC and loudness. Always check the join's texture with a spectrogram.
  - For film cues, hand-pick two hits (librosa onset peaks with matching loudness after them).
  - Example: "Apprehensive Journey", final hit 137.253 s looped to the hit at 14.106 s, 59 repeats, 2:01:27.
  - Delivered as `renders/loop_2h.mp3` and `renders/loop_2h.mp4` (cover art at 1 fps).
  - **Heroic-only version (2026-12-14, for an awards ceremony):**
    - Mapped key mode (major/minor), spectral centroid and loudness per 5 s, then cut out the dark 1:00–1:50 stretch and the minor-key tail.
    - Body: 14.106–48.76 joined to 123.58–137.253 (0.4 s crossfade, texture-matched), with the 137.253 hit looping back to the 14.106 hit.
    - 48.3 s body × 149, 2:00:23, at 128k: `renders/loop_heroic_2h.mp3` / `.mp4`.
    - **v2 after the user said "cut is too sudden":** never jump hit-to-hit with a 20 ms crossfade.
      - Let the hit ring out (about 1 s), then use a 2 s equal-power blend into the quiet build-up before the target section (138.25–140.25 → 9.0–11.0).
      - The swell join is a 1.2 s blend (49.0–50.2 → 122.6–123.8).
      - The 57.65 s cycle repeats 129 times. A 75 s preview of both joins: `renders/loop_heroic_preview.mp3`.
