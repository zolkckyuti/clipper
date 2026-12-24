# Stickman science stories (YouTube channel, user references 2026-12-23)

Goal: long 16:9 stickman stories for a science channel. "Use the best scripts, make the best stories."

## References (Drive, copies in `footage/refs/stick/`, not in git)
| File | What we take |
|---|---|
| "What If Your Dad Secretly Trained You for 15 YEARS" (19:10) | **Main reference**, look and script. Real science hidden in a family story |
| "POV: You Wake Up in 2010 With $100" (10:18) | Same ball-head look, simpler; dated beats, a rival friend, one object that carries the story |
| "Everyone Was Chosen by a God" (18:35) | Blocky 3D, not our look. Story lesson: the narrator tells the viewer what nobody else noticed |
| "How to Make Viral AI Animation Videos" (20:11) | Process: one recognisable character kept identical, character sheet first, story and dialogue before pictures |

## Why the "Dad" script works
- Second person, present tense, short sentences. About 135 words a minute including pauses, about 2,570 words.
- First 60 s: the title question, an absurd picture, one real fact, the far end of the story (15 years later), then a promise and two planted mysteries.
- **One number that grows** (1 % a week) and one real science fact per beat, explained by something funny happening.
- Numbered levels, "close calls" and running jokes come back every level.
- The answer is on screen from the first second (the book on the shelf). The ending pays off that clue, then two smaller ones, then one last surprise.
- An emotional line sits under the joke.
- About 17 clear picture changes a minute, plus movement inside every shot.

## Our look
- Ball head, thick dark outline, one hard shadow side and one rim light; rich rooms with one warm light source against a cool wall.
- **Pip**: cream head, plum hair tuft, yellow raincoat, red boots. Same in every video. Do not copy the reference characters (red R jacket, green cardigan, black suit).
- Text: Luckiest Guy with an outline, labels on a thin line from a dot. No pills or cards.
- Code: `src/stick/rig.tsx` (character), `src/stick/sets.tsx` (sets, props, ant), one file per video. `stick/tts_lines.py` (voice line by line), `stick/stills.sh`, `stick/render.sh`.

## Order of work
Script with fact table, voice, stills of every shot, fix, render, check. Every spoken fact needs a source.

## Pace: never static (user, 2026-12-23)

The user on the first look test: "add change in scenes or something... we dont want static". Reference: a 1.1M-view Roblox story
TikTok (@aqibsir3060, 119 s). What it does, measured: roughly 100 shots, one every 1.2 s; a new angle or place on almost every
sentence; every noun is shown (piggy bank, contract, calendar); one word at a time as caption; each shot has an action in it.

Rules for our videos:

- A new shot about every 1.1 to 1.5 s in the opening; no shot over about 1.7 s there. Slower beats are allowed later, but only on purpose.
- Change the PLACE, not only the zoom: rotate rooms, inserts (hands, objects, calendar, face) and flat ray backgrounds.
- Someone moves in every shot: run, jump, fall, chase, throw. Standing and blinking does not count.
- Cuts enter with a short whip, punch or drop (0.2 s) that continues the movement.
- One word at a time caption, bottom centre.
- Keep narration sentences short, so each one buys a new picture.

Example: `src/stick/HalfFast.tsx` (33 shots in 37 s), voice `stick/001-half/open2.txt`, places in `src/stick/sets2.tsx`
(throat, street, bathroom, living room, garage). `src/stick/HalfOpen.tsx` is the old slow version (10 shots).
Its music is "Monkeys Spinning Monkeys" by Kevin MacLeod: credit it in the description.

## 3D sets with paper characters (user, 2026-12-23)

The user asked: "make the background 3d? but the characters are 2d and paper-like". Look test: composition `Paper3` (first 14 s of the fast
opening, same cuts, voice and sounds).

- `src/stick3/paper.ts`: turns any SVG drawing (Pip, Nora, cat, ant) into a paper cut-out: white cut edge, grain, thickness, bend, real shadow.
- `src/stick3/sets3.ts`: toy-like 3D sets (kitchen, living room, bathroom, street, throat, sunburst), toy car, capsule.
- `src/stick3/Paper3.tsx`: shot list, camera, lights, depth of field. Characters pose at 15 fps, the camera moves at 30 fps.
- Living things are paper, things and places are 3D. Height numbers stand in the scene as paper letters.
- Stills: `stick/stills_gl.sh Paper3 <new folder> <frames>`. Render: `GL=--gl=swangle CONC=2 bash stick/render.sh Paper3 <name>`.
- The pace rule above still applies: no static shots.

## Target look: Rick Clips (user, 2026-12-23), replaces the paper look

The user called the `Paper3` test "mid" and sent references. Main target: Rick Clips ("The Spike Effect"): "those look sharp, not AI looking".

- 2D stickman with a thick dark outline and flat shading, NO white paper edge, standing in a realistic 3D world.
- World: real textures (brick, wood, tile, leather), many props, believable scale, one strong light with hard shadows, bright windows at night.
- Shots are close or low, with depth; captions are 1-2 words, white with a black outline.
- References in `footage/refs/stick3d/` (not in git): spike (Rick Clips), genetics, iq, weakest, blood, tutorial.

Method: `tools/bl/ph.py` fetches CC0 Poly Haven models and textures into `footage/ph` (not in git). `tools/bl/kitchen.py` builds the kitchen in
Blender (`pip install bpy` in a venv, here `/root/bl`) and renders views `wide` and `floor` with Cycles.
A 1920x1080 frame takes about 2 minutes on this CPU, too slow for a whole video. Idea, not tested yet: bake the light of each room once in
Blender, then render the frames in three.js. Known flaws: black corners on the window frame, an empty black picture, the pill dome looks messy.

## Character: Een (user, 2026-12-23), replaces Pip

The stickman is named "Een" and is drawn from the user's Roblox avatar (`src/stick/een.tsx`, same props as `Pip`; `peek` turns the body away but keeps the face):
spiky black hair over one eye, amber eye, white tee, black tie, one white earbud cable, one white flower, baggy black trousers.
User: "keep it simple, like some japanese y2k style", no umbrella, no katana. Flat shapes, few details.
The pale face is our choice, so expressions read; the avatar has a black dog head. The older `Half*` and `Paper3` shots still use Pip.

Marvel topics (user likes them, 2026-12-23): use the power and the science, never the suit, logo, film clips, film music or poster art. First one:
`stick/002-spider/SCRIPT.md`. Sets: `tools/bl/kit.py` (helpers), `kitchen.py` (views wide, floor, ceiling, bite, eggs), `street.py` (skyscraper, not finished).

## Channel format (user's plan, 2026-12-23)

"8-10 minute long-form Marvel-themed sciency videos, and a Short with a cliffhanger to attract attention to the long-form video."

- **Long video:** 16:9, 8-10 minutes, about 1,150-1,450 spoken words. One power per video, real science, a story with a cold open, clues and an ending.
- **Short:** 9:16, about 40 seconds, rebuilt for vertical. Same story told fast, cut right before the answer, long video set as its "Related video".
- **Marvel only by name and power:** no suits, logos, film clips, film music or poster art. Keep Marvel names out of the channel name and logo.
- Each script needs its own story and structure, not the same template with a new power.

Queue (ideas; view numbers and facts not checked yet): 002 spider bite (script done); Hulk's strength for 24 hours; Wolverine's healing;
Captain America's 70 years in ice; Magneto and the iron in your blood; Iron Man's suit and g-forces; Ant-Man (script 001 can be reworked into it).

## Moving method: plates (2026-12-23)

- `bash stick/plates.sh street:far kitchen:bite ...` renders each background once in Blender without characters, plus its camera and depth, into `public/stick/plates/` (not in git, re-render when missing). About 1 to 2 minutes each. `DEPTH=1` redoes only camera and depth.
- `src/stick4/world.ts` lays the picture back over its depth, so the camera can really move through it, and stands the drawn characters inside as cards with shadows. Shots: `src/stick4/SpiderTest.tsx`.
- Render: `GL=--gl=swangle CONC=2 bash stick/render.sh SpiderTest stick_002_test`. Measured: 445 s for 23.1 s of video, so about 3.2 hours for 10 minutes, plus backgrounds.
- User on the first city: "looks really empty", "looks dead". The city must read as Manhattan: skyline, glass and setback towers, packed avenues, shops, trees, water tanks, clouds. The user called the new one "much better". Never ship an empty block-building background.
- Voice (user pick 2026-12-23): ElevenLabs "Revenant" (`b3tuFWghbXYRa9Cs9MJf`, model `eleven_v4`), whole script in one take, not line by line. The old blended Kokoro voice was "weird". `stick/vo_el.py` shortens pauses and keeps exact word times for captions. About one credit per character; show the cost before each recording.
- `street:<view>_b` is the same view without our building, loaded behind the front picture, so moving cameras show real city past the edge. `src/stick4/traffic.ts` drives the middle lanes, which the plates leave empty. Render `street:far` before the kitchen: its picture is the view from the window.

### Voice for 002, state on 2026-12-23
- Recorded and checked word for word: parts 2, 3, 4, 7, 8, 9, 10, 11 in `stick/002-spider/voice/` (audio and word times). Part 1 is `test_revenant.mp3`.
- Missing: parts 5, 6 and 12 (1,968 credits). ElevenLabs answered "Unusual activity", switched off free access and asked for a paid plan. Ten requests had been sent at once. Do not work around the block. After it is lifted, record one part at a time.
- Tools: `stick/el_fetch.py` (audio and word times out of a saved status result), `stick/check_take.py` (does the take say the script).

### How a part of the long video is built (part 2, 2026-12-23)
- `stick/002-spider/pNN.txt` (lines with the pause after each) and `voice/pNN.words.json` go through `stick/vo_el.py`, which writes `spider_pNN` (sound and word times).
- `src/stick4/film.tsx` holds everything the parts share: stage, characters as cards, silk threads, props, captions, whip cuts, sounds, music. A part is only a list of shots, see `src/stick4/Spider02.tsx`.
- Characters: `een.tsx`, `spider.tsx`, `cat.tsx` (orange tabby, never impressed; `tailL`, `paw`, `lid`, `look`).
- Places: `kitchen.py` views bite, wide, counter, high, fridge, shade, floor, hero; `science.py` views dna and lab. Each takes about 100 s.
- Real-looking things that fly or fall: `tools/bl/prop.py --view kettle|pan|plant|apple|board|gift --square --w 700 --out public/stick/props/<name>.png`.
- `bash stick/shot_frames.sh <part.tsx>` prints one frame per shot. Look at all of them with `stick/stills_gl.sh` before the full render.
- To get closer, use zoom (`z`) more than moving forward (`o`): moving far forward tears the edges of near things such as the table cloth.
- Keep small things out of the caption area (bottom 12 % in the middle), and dark characters off dark backgrounds.

### Script 002, part 3 (the sense), 2026-12-23

- Built and sent: `src/stick4/Spider03.tsx`, 40 shots, 45 s, render `renders/stick_002_part3.mp4`. Parts 1 (test video), 2 and 3 exist.
- New places: `bedroom:bed`, `bedroom:bedn` (night), `bedroom:fan`, `science:arm`, `science:leaf`, `street:curb`, `kitchen:win`, `kitchen:winop`. `street:far` must exist before the bedroom, whose window shows it.
- Plates to render again in a new container: `bash stick/plates.sh kitchen:win kitchen:winop bedroom:bed science:leaf science:arm bedroom:bedn bedroom:fan street:curb` (about 10 minutes).
- From part 3 on, Een has spider hairs on his arms (`hair={1}`, `wind` moves them). Keep them in later parts.
- Framing: close-ups use zoom (`z`) with only a small forward move; hands stay at x 110 or more beside the head, or they cover his eye. The `win` view is too tight for Een, so only the cat goes there, on the sill.

### Script 002, parts 4 to 12, 2026-12-23

- All twelve parts exist as code: `src/stick4/Spider02.tsx` to `Spider12.tsx`; part 1 is `SpiderTest.tsx`. All voices are recorded (parts 5, 6 and 12 on the paid Starter plan).
- `src/stick4/cast.tsx` holds what parts 7 to 12 share: Een with spider hairs, cat, fly, spiders, gecko, silk, rings, wind, dust, shoes.
- User decisions: do not ask for a prompt per part ("just send when done"). **The Short is one part of the long video, kept 16:9 inside a 1080x1920 frame with black bars above and below.** This replaces the older "rebuilt for vertical" plan.
- `thing()` size: `h` is metres per 410 drawing units, so small props need a large `h` (shoe about 1.7).
- Framing: `o` is [right, up, forward]; raising the camera lowers the subject. A face close-up on the wall needs about `o: [0, -0.03, 0.1], z: 1.15`, or the caption covers the mouth. Small things in `street:far` need `z` around 3.
- Always look at one still per shot before a full render. Common faults: subject below the frame, caption over a face or hand, props too small to read.
- `stick/stills_gl.sh` makes a bundle of about 1 GB per run and deletes it at the end. If the script is killed, delete that bundle by hand; 27 leftovers once filled the disk and broke renders and a plate.
- Finished 2026-12-23: all 12 parts, the full video (8:49) and the Short were made. Posting text: `stick/002-spider/POST.md`.
- Part 1 (made as a test) ends with the first lines of part 2, which suits the Short. In the full video it is cut at 16.87 s, or those lines play twice. When writing a new video, give each line to one part only.
- `python3 stick/glitch.py <video>` finds blank or flashed frames. Run it on every render. Speed lines and silk that pass through the camera turn the whole frame white.
- A small mistake in a finished part: render only that stretch (`--frames=A-B --muted`) and put it in with `stick/patch.sh`.
- Render time measured: 10 to 21 minutes per part, about 2.5 hours for 9 minutes of video.
- Channel art is in `stick/brand/` (profile pictures, banner, thumbnail of 002), made by `src/stick/EenPfp.tsx`, `EenBanner.tsx` and `SpiderThumb.tsx`. Banner: 2560x1440, whole figures and text inside the middle 1546x423 with a margin (the user rejected a version where Een was cut off at the chin). Thumbnail: 1280x720, bottom right corner free for the length.

## Series frame and script 003 (user, 2026-12-24)
- The user's frame: the Doctor gives a hero's power, it is fun for a few days, the science makes it miserable, the antidote brings Een back to normal.
  New regular: **"Your Crush"**, never named, sometimes saved, and she also helps him. Keep the problem, the antidote's catch and the ending new each time.
- Script: `stick/003-speed/SCRIPT.md` (The Flash's speed). A hidden second story carries the ending (the watch and the 7:30 table).
- Reference the user asked about: TOI, "Dans cette Ville, il est Interdit de MANGER.." (21 min, French). One absurd rule, "you" as the hero, cold open at
  the arrest that the story only reaches again at 9:02, a new shot about every 1.9 s (first 4 minutes), every joke object returns, last 3 minutes are about the mother. Copy the structure, never the story or characters.

### Script 003 built, 2026-12-24
- Parts are `src/stick4/Speed01.tsx` to `Speed12.tsx`, renders `renders/stick_speed_pNN.mp4`, posting text `stick/003-speed/POST.md`. Shared helpers: `src/stick4/flash.tsx`.
- **Auto-aim:** `export const ALL = tame(SHOTS, {shotIndex: ['een+crush', x, y, m]})` puts those characters at x, y of the picture with m metres in view. Face about 1.2, waist-up 1.5, two people 2 to 2.5. Rooms slide the camera, outdoors it turns.
- **Order of checks before a full render:** `bash stick/shot_check.sh 04` (runs every shot without a browser), `bash stick/sheets.sh <folder> Speed04` (one still per shot), `bash stick/pics.sh <folder> Speed04:910` (chosen frames). After it: `python3 stick/glitch.py` and `bash stick/look.sh <video> <sheet.jpg>`.
- One still per shot does not show passing traffic. In the side-on kerb view cars drove between camera and character; `film.tsx` now hides moving cars there. "odd" frames in the glitch check are worth opening.
- Close-ups outdoors in `curb` or `lane` show jagged pale edges round trees. Use `kerbx` (dark shopfront) for faces.
- Captions drop quote marks. `stick/patch.sh` splices by frame number and stops if the new pictures are not in (the earlier version once left a stretch out without saying so).
- **Memory:** a large Blender set (4 GB) beside a video render (6 GB) is too much and damages both. Finish all sets first. `stick/plates.sh` now reports a killed render. The park from above was rendered at 1920 wide with 20 samples: `W=1920 SPP=20 bash stick/plates.sh park:pitch`.
- Aerial views need filling too (trees with crowns, lake, road with cars, city round the edge); the first version was bare ground and looked dead.
- Finished 2026-12-24: all 12 parts, the full video (8:17, `renders/stick_speed_full.mp4`) and the Short (19.8 s, `renders/stick_speed_short.mp4`) were made and sent.
