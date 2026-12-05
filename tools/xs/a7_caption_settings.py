"""a7 caption settings copied VERBATIM from revwhoprick1-ship-it/me-editing @ claude/charming-gates-tzhexl
(853e836385a646ed5ffcf0ec9263f8cc70b0a32a), tools/xs/projects/a7.py. Do not re-tune or swap fonts (never Baloo)."""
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
CAP_OVERRIDES = [
    dict(t0=3.35, t1=4.40, font='lemonmilk'),                        # LEMON MILK line (refs switch faces line to line)
    dict(t0=6.25, t1=7.05, color='pink', quote=True),             # Emma quoted, coloured
    dict(t0=8.10, t1=11.05, color='cyan', quote=True),
    dict(t0=12.40, t1=13.05, font='lemonmilk'),
    dict(t0=19.80, t1=22.00, font='lemonmilk'),
]
