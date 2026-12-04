---
tags: [project, campaign, aspire, podcast]
date: 2026-12-04
---
# Aspire with Emma Grede x IShowSpeed (Clipping Culture)

Back to [[START HERE]] · style: [[AE full-frame style]] + the reference the user sent (template `src/byb/PodClip.tsx`)

- Brief: Google Doc 1Gdt919FJMZ6gHhIi115pVGfttwrMOzahoaL_jo38IFI.
  - Footage: only the IShowSpeed episode (Frame.io f.io/0wk6hURW, one 60-min 4K file, 17.8 GB).
  - Required: the Aspire logo on every clip, clearly visible (Dropbox kit → `public/emma/aspire_logo.png`, alpha boosted ×2.1 from the ~40 % file).
  - Original audio clearly audible; music must not drown it.
  - **No AI voices.** No made-up facts. English only.
- Caption tags:
  - TikTok: `@aspirewithemmagrede @emmagrede` + `#aspirewithemmagrede`.
  - Instagram: `@aspirewithemmagrede @emmagrede`.
  - YouTube Shorts: `@emmagrede`.
- CTA: rotate one per post between none, "Full episode on YouTube, Apple Podcasts, Spotify or wherever you listen." and "Watch the full conversation on YouTube."
- Engagement ≥ 0.5 %, likes visible, keep the post up 30 days, Tier 1–2 audience.

## Getting the footage
The Frame.io share page is a JS app; Playwright reads its network JSON. The asset has an HLS master on `sahls.frame.io`
(variants: 2160/1080/720/540/360 fMP4 + one AAC track; token expires about a day after the page load).
- ffmpeg `-ss` on that HLS gives broken NAL units. Instead, download `init.mp4` + the `N.m4s` segments for the window
  (segment n covers [(n−1)·d, n·d], d from `#EXTINF`), concatenate them, then mux video + audio with `-copyts`.
  The file keeps episode timestamps; `prep_ae.py` takes `"offset"` = the file's `start_time`.
- Full audio first (58 MB), then a fast small.en transcript of the hour (`.work/emma/ep_segments.txt`), then large-v3 on the chosen windows.

## Reference look (user's attached Short)
- 9:16 crops that cut with the speaker.
- Title: two-line caps title at the top, coloured key words.
- Logo: ASPIRE top right.
- Captions: heavy rounded caps low in the frame that build word by word, coloured and glowing key words.
- Notes: an italic yellow `*context*` line above the captions.
- Flashes: one-beat red/green colour flashes.

## Clips (2026-12-04)
- **pod_a** "Why Speed left his mom's house at 15" (29.8 s): cold open "My mom is the reason why I'm me… she doesn't understand this part"
  → $20 AdSense paycheck → moved in with his dad at around 15 → "she made my career".
- **pod_b** "What Speed does with his millions" (25.8 s): only bought two cars → money goes into tours/content → first big purchase,
  mom a house and dad a car → "money does not turn me on".
- Camera: `kreek/pod_cam.py` from scene-detected shots (per-shot cx, since the episode's own close-ups vary) + punch words.
- **pod_c** "What school was like for Speed at 16" (28.5 s) and **pod_d** "Why Speed skipped the brand deal" (26.2 s), 2026-12-04.
  The episode's own close-ups vary in position, so every shot in `pod.shots` carries its own cx (measured on gridded 4K frames).
