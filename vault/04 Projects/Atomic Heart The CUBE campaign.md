---
tags: [project, campaign, cube, atomic-heart, clipfarm]
date: 2026-12-14
---
# Atomic Heart: The CUBE – Trailer Reaction (Clip Farm, Content Rewards)

Back to [[START HERE]] · style: [[Bar style]]

- **Campaign:** contentrewards.com/c/campaigns/d3f04fab-…
  - **Pay:** $2 per 1K views; min $2.50, max $350 per clip.
  - **Platforms:** TikTok, IG Reels, YT Shorts.
  - **Brief:** Google Doc "ClipFarm x Atomic Heart: The Cube, Wave 1".
- **Rules:**
  - **Footage:** ONLY the provided footage, from Dropbox "Wave 1". Outside clips are rejected, and so are split-screen edits.
  - **Captions and tags:** tag no one. Captions are written by the clipper, in English, with no ad words (wishlist, buy, link in bio).
    #TheCube is optional; never #ad or #sponsored.
  - **Audio:** the clip's own sound or the app's sounds only, so no added music.
  - **Posting:** Dec 10–17. Posts stay up 30 days with likes visible.
  - **Audience and pages:** 0.5 %+ engagement, 40 %+ of views from US/UK/CA/AU. Gaming pages only; meme or entertainment pages
    only if they already post gaming content.
  - **Not allowed:** fake leaks or features, NSFW content, bait posts.
  - **Streamer reactions:** positive ones only.
- **Footage:**
  - **Dropbox:** the folder zip is 4.68 GB. The server ignores byte ranges, and the zip uses data descriptors, so stream_unzip fails.
    The workaround is a stream splitter (scratchpad `zsplit.py`) that walks the local headers and finds each entry's end by the
    "data descriptor + next header" signature, then saves only the matching names.
  - **Contents:**
    - MAIN TRAILER: a vertical 150 s cut with a blurred fill.
    - SUPPLEMENTARY TRAILER: "The CUBE - Announcement Trailer", 4K 16:9, 90 s. We used this one.
    - TEASERS: 5 clips.
    - STATICS: key art.
    - STREAMER REACTIONS: about 16 broadcasts (xQc, Ludwig, Emiru, …). xQc's and Ludwig's are lukewarm or negative ("goon slop"),
      so they were not used.
- **Clips (2026-12-14), built with `kreek/cube_build.py`** (square crops of the 4K source; audio ranges listed separately from the shots):
  - **cube_reveal:** "it's in the sky, a giant cube… what if it was always there…", with L-cuts over cube and world shots.
  - **cube_monsters:** 23 fast monster and fight shots over trailer audio 52–70.5.

## Wave 2: Gameplay Reaction (2026-12-19)
- **Brief:** Doc "ClipFarm x Atomic Heart: The Cube, Wave 2". $1.50 per 1K, $350 max, $2.25 min payout. Posting Dec 18–31.
- **User rule:** gameplay only, not even the trailer.
- **Brief rules:** only the Dropbox gameplay or trailer files; no split-screen; clip sound or app sounds only, so no added music
  or SFX; no tags, no ad words; #TheCube optional; posts stay up 30 days; likes visible; 0.5 %+ engagement; 40 %+ T1; gaming pages
  only (meme or entertainment pages if they already post gaming); one edit per post. Best moment: "the world turns mid-fight".
- **Footage:** Dropbox gameplay zip (2 GB, stored): Aztecross (23 min), MathChief 1 and 2, Punish (29 min). These are narrated breakdowns
  that cut trailer b-roll in, so use only the gameplay stretches. Saved to `footage/cube2/src/{azte,math1,math2,punish}.mp4`, with
  small.en transcripts in `tx.txt` and `*.words.json`.
- **Clips (mix_build):**
  - cg_rotate: Aztecross "rotating the same way for all servers… gravity will literally shift you sideways", over floating rocks
    and the tilted cross-section world.
  - cg_boss: the tractor giant ("straight up a transformer") and the hammer boss. The turnip line was cut because no turnip footage exists.
- **Unused:** MathChief's train that rides the cube's rotation (math2 0–100 s, talk only); the social hub with a house and animals (math2 ~436–470 s).

- 2026-12-21: Wave 2 added "Long Gameplay.mov" (4K60 ProRes-size h264, 18.6 GB, 25.7 min, raw gameplay, no voice) to the Dropbox gameplay folder. Kept at footage/cube2/src2/; cut only the needed windows to 1080p (cut/s1 = 1033-1068 s snow fight + explosion, s2 = 1335-1355 s ice wall + lightning boss). Wave 1 closed Dec 21 3 PM EST.
- cg_ice (2026-12-22): explosion cold open + ice/lightning boss fight, game sound only.

## Batch 2026-12-22 (second)
- **cg_jump** (Long Gameplay.mov 16:10–16:46): jump off the island, glide over the city, land, purple creature fight. Own sound only.
- **Wave 2 folder:** https://www.dropbox.com/scl/fo/kvxar4la18anam8ikbfl7/AA7tuOcpNeoVMJvh1enW3Do?rlkey=tltpl6aps86hesw9qij8p8am6&dl=0
  (Long Gameplay.mov, Punish Gameplay, Aztecross, MathChief 1/2). ffmpeg can cut windows straight from the `dl=1` file link with
  `-user_agent "Mozilla/5.0" -ss <start>`, so the 18.6 GB file never has to be downloaded.
- Still unused: the lab fight and underwater tank (21:30–22:14), the forest drop-in (10:10–10:42).

## 2026-12-24
- **cg_veg** (Long Gameplay.mov 21:41–22:31): lab fight, boss bar, the giant plant boss, flooded room, lightning, he goes down. Shots in `kreek/clips/cg_veg.mix.json`;
  window 22:06–22:40 is `footage/cube2/src2/c5.mp4`. Some of the later boss seconds were also in cg_ice. Direct file link pattern: `.../AP-HEnoBLSWT3mZbHSvcczc/Long%20Gameplay.mov?rlkey=...&dl=1`.
- Still unused: forest drop-in (10:10–10:42) and the forest shots after 22:33.
- 2026-12-24, user asked for an AI voice, sound effects and phonk "if allowed". Not baked in: the rule is clip sound or app sounds only. The notes say nothing
  about AI voice by name. Route given: TikTok's own text-to-speech and sound library, added in the app when posting.

## Batch 2026-12-25 (four clips, creator voice over clean gameplay)
- **How:** the creators (Aztecross = `azte`, MathChief 2 = `math2`) talk over the same shots as `Long Gameplay.mov`, so the voice comes from their file and the
  picture from the clean 4K original. `kreek/mix_build.py` now has `"bed"` (the shots' own gunshots and explosions under the voice; it is clip sound, so
  allowed) and `"eq"` (lift dark footage). Specs: `kreek/clips/cg_{train,zone,ritual,powers}.mix.json`.
- **cg_train** (train that rides the rotating cube, math2 0:24 and 1:01-1:15; long 24:55-25:32), **cg_zone** (five minutes in the cross section, azte 6:06-6:39;
  long 13:15-13:58), **cg_ritual** (pillars, statue, monument, forest giant, azte 10:05-10:22; long 19:35-21:20), **cg_powers** (electric ball, blocks, freeze,
  pulse, azte 16:39-17:02; long 17:16-17:45, 21:30, 22:40-23:40).
- **Still unused voice:** no ammo, no melee "pretty much just die" (azte 14:15-14:31), lose your backpack when you die (7:57-8:10), editor AFK for 30 minutes and still
  alive (11:26-11:38), raids "definitely yes" (12:43-12:50), "Is the cube itself the enemy?" (math2 2:31-2:50). punish and math1 have only game voices.
- Grade one clip at a time (about 5 GB of memory each); renders fail with "disk space is low" under about 10 GB free: delete old Remotion bundles in the scratch folder.
- Reminder: the brief closes Dec 31.
