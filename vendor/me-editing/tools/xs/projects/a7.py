"""Aspire with Emma Grede (IShowSpeed episode) -> a7: 'Speed has been barking since he was a kid'
(13:35.35-13:53.70 + 13:23.45-13:28.70 + 13:28.72-13:31.45 ending).

deagzzz style compiled from ALL refs (short1-7 + Limes), only things the refs actually do:
- 3:4 frame (refs are 1440x1920 / 1080x1440): rendered 1080x1920 with CROP_PAD=240, cropped to 1080x1440; 60 fps like the refs
- camera follows the speaker's head (x + y, HEAD_FOLLOW), face held in the upper third
- captions centred at ~47% of the frame (fixed band, chest level), word-by-word, LEMON MILK with the moving white
  stripe shine (vipfx_text), coloured words italic + glow, some lines in Montserrat; second speaker quoted + coloured
- *ASTERISK* action text (italic, coloured glow, typed on) with keyboard typing SFX; at the top when someone is talking
- red wash + anime speed lines on the shout word (short4), green wash payoff, B&W flashback with *FLASHBACK* (short4)
- no mid-clip emojis; ending = Speed Edits CC 3 (desaturated, hazy) + ONE emoji in the middle + *TEXT* -> fade out
- watermark position (bottom centre) holds the required Aspire logo
Campaign: episode footage only, Aspire logo visible, verbatim captions, true text, music under the voice.
"""

NAME = 'a7'
SRC = 'footage/aspire/ep.mp4'
SRC_STATIC = 'xs/a7_g/00.mp4'
SRC_W, SRC_H = 1920, 1080
VH = 1080
FPS = 60
CROP_PAD = 240                 # 1920 - 2*240 = 1440 -> 3:4 after the final crop
HEAD_FOLLOW = True
HEAD_Y = 700                   # face centre row in the 1920 canvas = 32% of the visible 3:4 frame
import os
GRADE = os.environ.get('A7_GRADE', 'poori_cc1')   # main CC (e.g. ae:GOLD_CC); ending: SE CC 1 (seg grade + se_cc black flash 61.5%)
CC_MIX = 0.85     # CC a tiny bit lighter (graded 85% over source)
ZOOM_MUL = 0.95   # zoom out a tiny bit
GRADE_AUTO = True
ALLOW_EARLY_FX = True
STEMS = [('footage/aspire/a7_stem.wav', 800.0, 40.0)]
WORDS = [('footage/aspire/ep.words.json', 0.0)]
CENSOR = {}
FIX = {}

# per-word fonts like the refs: white words Montserrat ExtraBold, accent words Poppins ExtraBold Italic /
# LEMON MILK / Montserrat Black, shout words LEMON MILK red outline
COLORS = {
    'BARKING': 'red_outline:lemon',
    'SINCE I WAS A KID': 'green:italic:poppins',
    'THE SAME': 'yellow:italic:poppins',
    'VIDEOS': 'yellow:montblack',
    '11 12 YEARS OLD': 'yellow:italic:poppins',
    'WHO I WAS': 'green:italic:poppins',
    'EXPRESSIVE KID': 'green:lemon',
    'DANCING': 'yellow:italic:poppins',
    'LAUGHING': 'yellow:lemon',
    'SPEED': 'yellow:italic:poppinsblack',
    'PERSONALITY': 'red_outline:lemon',
    "IT'S JUST ME": 'green:italic:poppins',
}
LINE_CHARS = 18
MAX_WORDS = 5
BREAK_BEFORE = [
    "I'VE BEEN BARKING", 'SINCE I WAS', 'I HAVE VIDEOS', 'WHEN I WAS', '11',
    'ARE YOU KIDDING', 'DID YOUR', 'WHAT ARE', 'NO, IT', "IT'S JUST LIKE",
    'WHO I WAS', 'I WAS JUST', 'AN EXPRESSIVE', 'ALWAYS', "IT'S JUST ME",
]
CAP_Y = 850                    # caption band centre ~ 240 + 0.47*1440
CAP_STYLE = dict(preset='vipfx_text', size=76, font='montserrat')
CAP_TRACK = False
# a different pack text preset on every caption (vipfx Texts L0-L7, Speed Edits text_anim groups, poori), each with its own XML entrance anim
CAP_PRESETS = [
    'vipfx_text', 'vipfx_text_popup', 'se_text4', 'vipfx_text_scale', 'poori_text_shine', 'vipfx_text_money',
    'se_text1', 'vipfx_text_colorchange', 'se_text3', 'vipfx_text_fade', 'poori_text', 'se_text3',
    'vipfx_text_popup', 'se_text1', 'vipfx_text_fade', 'poori_text_green_stroke', 'vipfx_text',
    'vipfx_text_realization', 'vipfx_text_scale', 'vipfx_text_texture', 'poori_text_blue_pop', 'vipfx_text_stroke', 'se_text2',
]

MUSIC = dict(
    src='public/resources/EDITING RESOURCES/BGSONGS/lil peep - nuts Slowed to perfection [most wanted vibe].mp3',
    start=44.65,            # song's beat drop (68.25 s) lands exactly on the ending cut (23.60 s)
    rate=1.0, rel_db=-8.5,  # refs: song ~8 dB under the voice (Limes: voice -10.9 / song -19.1 LUFS)
    fade_out=0.9,
    boost=dict(seg=2, off=0.0, db=5.5),   # ending: source muted, song up (Limes closer: song -14 LUFS)
)
DUCK = False
SFX_NORM = True
G, R, Y, C = '#16f014', '#ff1f14', '#fdf418', '#24eeff'
ENTER = [None]
TOPY = 330                     # asterisk text row while someone is talking (refs: ~10% from the top)

SP, EM, CU = 1020, 900, 960    # face fallbacks (source px)

SEGS = [
    dict(
        aud=[(815.35, 833.70, 'pin_in', 'pin_out')],
        v=[
            ('sync', 'face', 420, 1.06, 2.09, SP),   # 0.00 "I've been the same ever since I was a kid."
            ('sync', 'face', 420, 1.24, 1.30, SP),   # 2.09 "I've been barking since I was a kid."
            ('sync', 'face', 420, 1.12, 1.02, SP),   # 3.39 "I have videos of me barking"
            ('sync', 'face', 420, 1.28, 1.22, SP),   # 4.41 "when I was 11, 12 years old." (B&W flashback)
            ('sync', 'face', 380, 1.08, 1.48, EM),   # 5.63 Emma laughs: "Are you kidding me?"
            ('sync', 'face', 420, 1.12, 1.46, SP),   # 7.11 "Yeah. It's just like-"
            ('sync', 'face', 380, 1.06, 1.48, EM),   # 8.57 Emma: "Did your parents go like,"
            ('sync', 'face', 380, 1.24, 1.48, EM),   # 10.05 Emma: "what are you doing?"
            ('sync', 'face', 420, 1.08, 1.56, SP),   # 11.53 "No, it was just not, it's just like who I was."
            ('sync', 'face', 420, 1.22, 2.28, SP),   # 13.09 "I was just an expressive kid,"
            ('sync', 'face', 420, 1.30, 1.00, SP),   # 15.37 "always dancing,"
            ('sync', 'face', 420, 1.12, 1.25, SP),   # 16.37 "always was just laughing,"
            ('sync', 'face', 400, 1.06, None, CU),   # 17.62 close-up
        ],
        enter=[None, 'punch', None, 'bw', None, None, None, 'punch', None, None, 'punch', None, None],
        float=True,
        fx=[
            # "BARKING": red wash + anime speed lines + shake (short4 "WAKE THE F UP")
            dict(kind='wash', at=2.30, dur=0.48, color=R, intensity=0.95),
            dict(kind='speedlines', at=2.30, dur=0.45, intensity=1.0),
            dict(kind='se_shake', at=2.30, dur=0.55, n=1, intensity=0.52),
            # "when I was 11, 12": B&W flashback + *FLASHBACK* at the top (short4)
            dict(kind='glitch', at=4.41, dur=0.26),
            dict(kind='whiteflash', at=4.41, dur=0.16),
            dict(kind='se_shake', at=4.41, dur=0.42, n=3, intensity=0.42),
            dict(kind='action', at=4.45, dur=1.15, text='*FLASHBACK*', color='white', preset='vipfx_text', font='poppins', anim='type', size=64, y=TOPY, italic=True),
            # Emma laughing -> *EMMA LAUGHS* at the top
            dict(kind='whipblur', at=5.60, dur=0.20),
            dict(kind='action', at=5.66, dur=0.72, text='*EMMA LAUGHS*', color='pink', preset='vipfx_text', font='poppins', anim='type', size=60, y=TOPY, italic=True),
            # "what are you doing?" hit
            dict(kind='se_shake', at=10.05, dur=0.45, n=2, intensity=0.40),
            dict(kind='whipblur', at=11.50, dur=0.20),
            dict(kind='se_shake', at=15.35, dur=0.38, n=3, intensity=0.36),
            dict(kind='whipblur', at=17.60, dur=0.18),
        ],
    ),
    dict(
        aud=[(803.45, 808.70, 'pin_in', 'pin_out')],
        v=[
            ('sync', 'face', 420, 1.08, 2.55, SP),   # "I would just say Speed is just my"
            ('sync', 'face', 420, 1.26, 1.06, SP),   # "personality."
            ('sync', 'face', 420, 1.16, None, SP),   # "It's just me."
        ],
        enter=[None, 'punch', 'punch'],
        float=True,
        fx=[
            dict(kind='whipblur', at=0.0, dur=0.20),
            dict(kind='se_shake', at=2.55, dur=0.42, n=2, intensity=0.40),
            dict(kind='wash', at=3.61, dur=0.52, color=G, intensity=0.88),
        ],
    ),
    # ending (all refs): whip-blur cut -> FREEZE frame, source muted + song beat drop, Speed Edits CC 3,
    # pack snow particles, ONE emoji pops big in the middle (overshoot + ghost echo, settles see-through, floats),
    # *TEXT* typed under it, fade to black. Text is true: "I've been the same ever since I was a kid".
    dict(
        aud=[], tail=3.20, grade='se_cc1',
        v=[(833.10, 919, 655, 1.10, None)],   # camera locked on the frozen frame
        freeze='first',
        nocaps=True,
        fx=[
            dict(kind='whipblur', at=0.0, dur=0.24),
            dict(kind='se_cc', at=0.0, dur=3.20, mode='cc1', intensity=1.0, opacity=0.615, freq=4.37, mag=0.75),  # cc.xml CC 1 flicker2 61.5%
            dict(kind='outro', at=0.0, dur=3.20, mode='fade', flicker=0.0),
            dict(kind='overlay', at=0.10, dur=3.05, src='xs/overlays/snow.mp4', opacity=0.55),
            dict(kind='emoji', at=0.24, dur=2.70, src='xs/emoji/mending-heart_2764-fe0f-200d-1fa79.png', size=230, x=540, y=830, mode='end', opacity=0.86, echo=True),
            dict(kind='action', at=0.42, dur=2.55, text='*NEVER CHANGED*', color='green', preset='vipfx_text', font='poppins', anim='type', size=70, y=860, italic=True),
        ],
    ),
]

GLOBAL_FX = [
    # required Aspire with Emma Grede logo, in the refs' watermark spot (bottom centre, ~83% of the 3:4 frame)
    dict(kind='watermark', f0=0, src='xs/aspire_logo.png', x=400, y=1400, width=280, opacity=0.95, boost=True),
]

SE = 'public/xs/sfx/se/'
SFX = [
    dict(src=SE + 'whoosh.mp3',         seg=0, off=2.24, len=0.17, vol=0.38),
    dict(src=SE + 'boom.mp3',           seg=0, off=2.30, len=1.20, vol=0.40),
    dict(src=SE + 'camera_shutter.mp3', seg=0, off=4.37, len=0.46, vol=0.40),
    dict(src=SE + 'typing.mp3',         seg=0, off=4.45, len=0.60, vol=0.34),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=5.55, len=0.17, vol=0.38),
    dict(src=SE + 'typing.mp3',         seg=0, off=5.66, len=0.55, vol=0.34),
    dict(src=SE + 'punch.mp3',          seg=0, off=10.03, len=0.41, vol=0.35),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=11.45, len=0.17, vol=0.38),
    dict(src=SE + 'whoosh.mp3',         seg=0, off=17.55, len=0.17, vol=0.36),
    dict(src=SE + 'whoosh.mp3',         seg=1, off=-0.05, len=0.17, vol=0.38),
    dict(src=SE + 'punch.mp3',          seg=1, off=2.53, len=0.41, vol=0.35),
    dict(src=SE + 'pop.mp3',            seg=1, off=3.60, len=0.21, vol=0.36),
    dict(src=SE + 'whoosh.mp3',         seg=2, off=-0.04, len=0.17, vol=0.40),
    dict(src=SE + 'pop.mp3',            seg=2, off=0.24, len=0.21, vol=0.40),
    dict(src=SE + 'typing.mp3',         seg=2, off=0.42, len=0.70, vol=0.34),
]
AUTO_FX = False
AUTO_SFX = False

CAP_OVERRIDES = [
    dict(t0=3.35, t1=4.40, font='lemonmilk'),                        # LEMON MILK line (refs switch faces line to line)
    dict(t0=6.25, t1=7.05, color='pink', quote=True),             # Emma quoted, coloured
    dict(t0=8.10, t1=11.05, color='cyan', quote=True),
    dict(t0=12.40, t1=13.05, font='lemonmilk'),
    dict(t0=19.80, t1=22.00, font='lemonmilk'),
]
