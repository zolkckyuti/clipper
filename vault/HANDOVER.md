---
tags: [index, handover]
date: 2026-12-22
---
# HANDOVER: read this first in a new chat

Written 2026-12-22 by the previous chat, which got too long. It supersedes the older rules in [[START HERE]]
where they disagree. `CLAUDE.md` (repo root) is still the rulebook and is loaded automatically.

## Where everything is
- **Repo:** GitHub `zolkckyuti/clipper`, branch **`ccr-9188a190-axwpyx`** (all work is here, not on main).
  Commit and push after every change (a stop hook enforces it).
- **Add to the new chat:** this repo, that branch. Nothing else is needed: every script, clip config, campaign note
  and this file live in it.
- **Not in git (gitignored, lost when the cloud container resets):** `footage/`, `public/byb3/`, `public/tl/music/`,
  `renders/*.mp4`, `.work/`. Re-download footage from the links in each campaign note. `footage/packs/` (the
  user's paid `presets_used.zip`: PERFECT/QUALITY/GOLD .ffx CCs, snow overlay, text presets) was re-uploaded and
  tested on 2026-12-22, but it is a paid pack and stays out of git, so a new container needs the zip again. Until
  then clips grade with `cc_fallback: "poori_cc1"`. Also regenerate `public/tl/music/*.wav` from `public/music/*.mp3`
  (loudnorm to -20 LUFS).
- **Vault (this folder):**
  - `vault/04 Projects/<campaign>.md`: brief, rules, footage links, clips made, unused moments.
  - `vault/04 Projects/Titles used.md`: every YT title sent; never reuse one.
  - `vault/02 Style Guide/`: Bar style, Retention playbook, references 2–4, deagzzz text styles.

## The user and how to work with them
- Runs a short-form clipping operation (Content Rewards / Whop / Reach campaigns). Posts from phone.
- **Reply style:** caveman mode (`.claude/skills/caveman`): terse, answer first. Files and commits stay in normal prose.
- **Always send the finished video with SendUserFile, `display: "render"`** (tap-to-play; "attach" opens a share
  sheet they can't save from), plus four copy blocks per clip: `Instagram caption:`, `Tiktok caption:`, `YT Title:`,
  `YT Description:`.
- They ask for batches like "1 clip each for X, Y, Z". Send each clip as soon as it's done.
- Never help get around a platform's age, ID or payout rules.

## The pipeline (one command chain per clip)
1. Footage → transcript: `python3 kreek/tx.py file.mp4` (faster-whisper small.en, word times → `file.words.json`;
   in git as `kreek/tx.py`; `kreek/txw.py` is the same with large-v3).
2. Optional composite: `kreek/mix_build.py spec.json` (shots + separate audio ranges, square crops) or
   `kreek/cat_build.py spec.json` (concatenate source ranges with their own audio).
3. Clip config `kreek/clips/<name>.ae.json` → `python3 kreek/prep_ae.py` (cuts, CC, cut lint: never cut mid-word or
   mid-sentence; list deliberate boundaries in `cut_ok`).
4. Build: `kreek/bar_build.py` (bar layout, or `"full": true` for 9:16) or `kreek/split_build.py` (streamer
   facecam-over-gameplay, `"layout": "stackbar"`). Both run a **retention lint** (first word ≤0.4 s, no shot held
   >2.5 s, dead air ≤0.6 s unless `silence_ok`, ≤20 s, hook needs a number or `hook_stake`).
5. Render: `bash kreek/rend.sh <names>` (bar;
   it loops `kreek/render_bar.sh` + `kreek/post_text.py`) or `bash kreek/render_split.sh <name>`.
6. Check a frame sheet (ffmpeg tile) before sending. Common misses: crop on a shoulder instead of the face,
   end-card text too wide, burned-in subtitles in the source showing under ours.
- Fresh container setup: `npm ci`, `pip install yt-dlp faster-whisper "opencv-python-headless<5"`. Chromium is preinstalled.
- Downloads: Google Drive "quota exceeded" → `yt-dlp` on the Drive view URL still works. YouTube is bot-checked
  (never bypass). Twitch VOD windows: `tools/twitch_seg_window.py`. frame.io: Playwright to sniff the HLS `main.m3u8`, then
  `tools/hls_window.py` (it sends a curl user agent; frame.io refuses Python's default one). Dropbox: ffmpeg cuts a
  window straight from the `dl=1` link with `-user_agent "Mozilla/5.0"`.
- **Grading speed:** `prep_ae.py` grades two halves in parallel. For 30 fps sources (podcasts, composites) set
  `"fps": 30` in the cfg: half the frames to grade, and the template still renders at 60. Keep 60 for real 60 fps gameplay.
- **One heavy job at a time:** a grade and a Remotion render together ran the 15 GB container out of memory
  (compositor SIGKILL). Queue them in one script: grade, build, render, next clip.

- **Colour matrix (fixed 2026-12-22):** ffmpeg converted HD footage with the SD matrix and Chrome read it as HD, so every earlier clip
  had shifted colours (red up, green down). `prep_ae.py` now hands Remotion a tagged bt709 file and both render scripts output bt709.
- **Late frames in the grade (fixed 2026-12-22):** the CC's mask images ran at 25 fps, so graded frames came out 1 to 3 frames behind the
  audio (and 60 fps gameplay a little uneven). `tools/xs/ae_cc.py` now runs them at the clip's own frame rate; `bar_build.py` also
  snaps crop switches to the real picture cuts.
- **Cam cuts on composites:** put shot lengths on the 1/30 s grid (`mix_build.py` keeps them exact), or crops switch a frame early.

## Live campaigns (2026-12-22) and their must-haves
| Campaign | Must-haves | Note |
|---|---|---|
| BYB x Trevor Lawrence | bar layout, phonk bed; YT desc = context + "Watch the next break live on Whatnot." + "Follow @BackyardBreaks for more breaks." + `#BackyardBreaks #TrevorLawrence #NFL #Whatnot #shorts #BBPulls` | Backyard Breaks campaign.md |
| Read The Room x Clix | full 9:16 + build-up captions + RTR watermark (`public/rtr/wordmark.png`); `#ReadTheRoomPodcast #Clix` | Read The Room x Clix campaign.md |
| Boxabl | show the whole home + say BOXABL; caption mentions Boxabl + `@boxabl`; no Kanye; never the stock/ticker | Boxabl campaign.md |
| The CUBE Wave 2 | **gameplay only** (no trailer), clip sound only, no tags or ad words, `#TheCube` optional; posts Dec 18–31 | Atomic Heart The CUBE campaign.md |
| NicoIsCold | Zoom trolling long-forms only; `#NicoIsCold`; crop above his burned-in subs; funniest line first | NicoIsCold and TimTheTatman campaigns.md |
| TimTheTatman FortniteFP | VOD 2962112970 00:39:25–2:13:45 only; first-person gameplay; `#FortniteFP`; **closes Dec 23 8 PM PT** | same note |
| Nana Hats | TikTok + IG only; white word-by-word captions, full 9:16, 15–30 s; `@nana.hats` + where to buy; no baked-in music | Nana Hats campaign.md |
| Beast Games | paused by the user ("no more beast games") | Beast Games World Champions campaign.md |
| VALORANT, Marathon, CUBE Wave 1, Jynxzi, TJR | ended or paused | their notes |

## Known problems worth fixing (ideas for the new chat)
1. **CC packs are back** (2026-12-22, second batch uses the real ones). Clips made 2026-12-18 to 2026-12-22 (first
   batch) used the stand-in grade: re-render anything still unposted.
2. Done: `kreek/rend.sh` is now in git (it used to live only in gitignored `.work/`).
3. Done: the cut whoosh now plays from `public/sfx/mg-swoosh.mp3`, which is in git (no more copying to `public/res/`).
4. **Retention lint is noisy on music/gameplay clips** (dead-air flags on game sound with no speech); many configs
   carry a blanket `silence_ok`. A lint that only checks speech gaps would be cleaner.
5. `vault/START HERE.md` still lists October rules that later ones replaced (caption placement, lengths, music);
   fold the current rules from `CLAUDE.md` and this file into it.
6. The 18.6 GB CUBE "Long Gameplay.mov" is only cut in two windows (`footage/cube2/src2/cut/`); its other fights
   (21:40 lab and water tank, 10:10 drop-in) are unused. Folder link: Atomic Heart The CUBE campaign.md.
7. The user's 2026-12-22 request to fix this list and review the whole pipeline was interrupted by a clip batch and is
   still open.

## Prompt for the new chat (paste this)
See the end of the previous chat, or: "Read `vault/HANDOVER.md` on branch `ccr-9188a190-axwpyx` of
zolkckyuti/clipper, then CLAUDE.md. Set up the container as it says, fix the 'Known problems' list where you can,
and then wait for my next batch request."

## Science stickman channel (started 2026-12-23)
- Guide: `vault/02 Style Guide/Stickman science stories.md`. Script 001: `stick/001-half/SCRIPT.md`; opening (37 s look test) = composition `HalfOpen`.
- Kokoro voice models are not in the repo: see the header of `inside-impossible/audio/tts.py` (files go in `~/kokoro`).
- The older 3D "Inside the Impossible" look was judged too weak by the user.
