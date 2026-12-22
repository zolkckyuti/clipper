---
tags: [style, sfx, music, licensing]
---
# SFX & music library

Back to [[START HERE]] · When to use what: [[Editing playbook]]

## Sound effects: `public/sfx/`
Meme SFX downloaded from myinstants.com (user-uploaded meme sounds; fine for meme edits, but they are not formally licensed: swap them if a platform flags audio).
`onset` = ms of silence before the sound actually starts. The code subtracts it so the hit lands on the frame.

| File | Length | Onset | Use for |
|---|---|---|---|
| vine-boom.mp3 | 1.3 s | 80 ms | the punchline / big reveal |
| fast-whoosh.mp3 | 1.2 s | 380 ms (peak 550 ms) | **default whoosh** for cuts/intro; code lines up the peak on the cut |
| whoosh.mp3 | 4.1 s | 70 ms | ❌ user disliked it, don't use |
| record-scratch.mp3 | 0.9 s | 40 ms | "wait what?" / disbelief |
| crickets.mp3 | 5.3 s | 120 ms | awkward silence / thinking |
| ding-2.mp3 | 3.0 s (use 1.5 s) | 140 ms | **default ding**: emoji pop, ranking reveal |
| ding.mp3 | 0.8 s | 120 ms | ❌ user disliked it, don't use |
| camera-shutter.mp3 | 0.5 s | 10 ms | freeze frame, flash |
| error.mp3 | 0.8 s | 110 ms | "AURA -N", fail |
| bruh.mp3 | 5.1 s | 200 ms | fail / disappointment |
| fahhh.mp3 | 6.4 s | 190 ms | big fail |
| huh-cat.mp3 | 7.3 s | 1320 ms | confusion |
| metal-pipe-clang.mp3 | 2.8 s | 170 ms | falls, impacts |
| taco-bell-bong.mp3 | 2.0 s | 80 ms | awkward reveal |
| oh-hell-nah.mp3 | 4.0 s | 20 ms | outrage reaction |
| rizz-sound-effect.mp3 | 1.9 s | 190 ms | smooth/aura moment |
| anime-wow.mp3 | 4.2 s | 180 ms | impressive moment |
| spongebob-boowomp.mp3 | 1.4 s | 180 ms | sad ending / outro |
| cha-ching.mp3 | 2.1 s | 180 ms (peak 640) | price appears |
| air-horn.mp3 | 3.0 s | 30 ms | hype / everyone screams |
| crowd-cheer.mp3 | 11.8 s | 380 ms | under real celebrations (trim ~6 s) |

## Music for NON-podcast clips (user's phonk list)
User's list (YouTube, slowed Brazilian phonk/montagem): Montagem Pegadora (Slowed) · Funk Abnormal (Slowed) · Montagem Alquimia · Pinky Smash – Eclipser (Super Slowed) · Acido III (Super Slowed) · Amor Na Praia (Slowed + Reverb) · Vem Pere Reka (Slowed) · Funk do Balkan (Slowed + Reverb) · Tipo Insta do Buzeira (Slowed) · Montagem Uranium (Slowed) · L.P. Rhythm – Versatile (Hardstylish Remix, slowed) · HIMXN, Nulteex – TAK TAK (Super Slowed) · Montagem Pegadora · fennecxx, DJ ALEX – Spooky (Super Slowed) · Funk Sigilo (Slowed).
YouTube audio can't be downloaded from the cloud box; only these were found on myinstants (copyrighted, short loops):
| File | Length | Analysis (librosa) | Use |
|---|---|---|---|
| montagem-alquimia.mp3 | 15.0 s | 107.7 BPM, intro build 0–3.92 s, **bass drop at 3.92 s**, body loops well from 4.6 s | **default**: play the intro so the drop lands exactly on the reveal |
| spooky-phonk-fennecxx(-spooky).mp3 | 11–12 s | 129 BPM, no intro (full energy from 0) | alt. hype bed |
| acido / acido_1e6rXyW.mp3 | 4–5 s | 172 BPM fragment | stinger only |
To use the others, the user can drop the MP3s into `public/music/`.

**Timing rule:** music drop = reveal frame (flash + money + ka-ching + vine boom all on the same frame). Quiet body under talk, intro build during the last ~4 s before the reveal.

## Music: `public/music/`
User wants **ONE meme song for the whole video** (no switching tracks), **loud**, and recognisable meme music (recognisable meme tracks beat generic royalty-free) and wants it **clearly audible**: bed ≈ 0.38–0.4 in gaps and ≈ 0.18–0.2 under speech (v3 used 0.2/0.08 and it was too quiet).

Kevin MacLeod (incompetech.com), **CC BY 4.0**. Put this in the video description when posting:
> Music: "Track Name" Kevin MacLeod (incompetech.com), Licensed under Creative Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/

| File | Mood | Use |
|---|---|---|
| du-bist-gut-genug.mp3 | **meme**: "Du bist gut genug" (myinstants, 7.3 s, loud master, loop it) | **user's current pick**: ONE song for the whole video, volume 0.32 / duck 0.17 |
| Jeopardy_Think.mp3 | **meme**: Final Jeopardy think music (myinstants, copyrighted) | **default** for questions / thinking silence (skip 150 ms) |
| Curb_Credits.mp3 | **meme**: Curb Your Enthusiasm credits (myinstants, copyrighted) | **default** for the awkward punchline / laugh (skip 600 ms) |
| Sneaky_Snitch.mp3 | sneaky suspense | the build-up / question |
| Investigations.mp3 | tense, mysterious | long silences |
| Monkeys_Spinning_Monkeys.mp3 | goofy | laughter / payoff |
| Fluffing_a_Duck.mp3 | goofy, bouncy | alternative comedy bed |

Trending phonk/pop songs are what many brainrot edits use, but they're copyrighted. Add them yourself in the upload app if you want that.


## Full songs (2026-10-25, from SoundCloud via yt-dlp; YouTube downloads are blocked)
Drop times (s) from `scripts/find_drops.py`; the first one ≥ the run-up you need is used.

| file | song | drops (s) | use |
|---|---|---|---|
| montagem-pegadora.mp3 | Montagem Pegadora (Slowed) | 15.7, 60.1 | card |
| funk-abnormal.mp3 | Funk Abnormal (Slowed + Reverb) | 2.9, 10.8, 43.7 | card |
| eclipser.mp3 | Pinky Smash – Eclipser (Super Slowed) | 8.4, 15.8, 21.1 | card |
| acido-iii.mp3 | Acido III (Super Slowed) | 21.7, 64.2 | card |
| amor-na-praia.mp3 | Amor Na Praia (Slowed) | 6.6, 13.5 | card |
| vem-pere-reka.mp3 | DJ Kinn – Vem Pere Reka (Slowed) | 21.1, 63.5 | card |
| funk-do-balkan.mp3 | Funk do Balkan (Slowed + Reverb) | 2.0, 11.9, 42.0 | card |
| tipo-insta-buzeira.mp3 | Tipo Insta do Buzeira (Slowed) | 19.3, 47.8 | serious podcast |
| montagem-uranium.mp3 | Montagem Uranium (Slowed) | 9.3, 37.0, 73.8 | card / serious |
| versatile.mp3 | L.P. Rhythm – Versatile (Hardstylish, slowed) | weak drops | spare |
| tak-tak.mp3 | HIMXN – TAK TAK (Super Slowed) | 2.0 (30 s clip) | spare |
| funk-sigilo.mp3 | Funk Sigilo (Slowed) | 5.4, 36.9 | card / serious |
| du-bist-full.mp3 | Du bist gut genug (full) | 2.0, 42.5 | funny podcast |
| joyful-chess-slowed.mp3 | joyful – Chess (slowed), non-DRM SoundCloud reupload by HijjeX (the official upload is DRM) | 2.4, 40.5, 84.7 (≈108 BPM, 150 s) | funny / hype 3D podcast (user added 2026-11-01) |
| blue-yung-kai.mp3 | Yung Kai – Blue (official audio) | beat in at **23.5** (≈80 BPM, 0.74 s per 2 beats) | wholesome podcast / W Speed |

**Rule (user, 2026-10-25): never use the same song for every video.** Rotate card phonk, and pick podcast music by mood.

## Suspense stings (user, 2026-12-22)
| file | sound | use |
|---|---|---|
| sfx/x-files.mp3 | X-Files theme sting (14.9 s) | secrets, mystery openings; about 0.2 volume, 3 s |
| sfx/sus-dexter.mp3 | "Sus" Dexter theme (11.2 s) | suspicious or tense beats before a reveal; about 0.17–0.22 volume, 3–5 s |

Never in campaigns that allow only the clip's own sound (The CUBE).
