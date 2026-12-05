"""Colour grades copied VERBATIM from revwhoprick1-ship-it/me-editing @ claude/charming-gates-tzhexl (853e836), tools/xs/build_xsf.py
lines 19-34 (ffmpeg -vf chains decoded from the poori / vipfx / Speed Edits CC packs). Do not re-tune."""
DEAGZZZ_GRADE = "hqdn3d=1.6:1.6:3.5:3.5,curves=m='0/0 0.06/0.045 0.48/0.52 0.80/0.89 1/1',eq=contrast=1.10:saturation=1.04:gamma=1.05,gblur=sigma=0.35,unsharp=13:13:0.65:5:5:0.0,cas=strength=0.58"
# Poori CC1 (preset_poori.xml L3-L9): highlightshadow(highlights=1.10, shadows=0.88) + satvib(sat=+0.155) + soft-light contrast + clean clarity
POORI_CC1_GRADE = "hqdn3d=1.5:1.5:3.0:3.0,curves=m='0/0 0.12/0.095 0.50/0.525 0.82/0.915 1/1',eq=contrast=1.12:saturation=1.155:gamma=1.04,unsharp=13:13:0.55:5:5:0.0,cas=strength=0.52"
# Poori CC2 (preset_poori.xml L31-L38): CC1 + cool cyan-teal multiply (-177.5°) & soft-light (-123.2°) balance + satvib(+0.155)
POORI_CC2_GRADE = "hqdn3d=1.5:1.5:3.0:3.0,curves=m='0/0 0.12/0.09 0.50/0.515 0.82/0.91 1/1':r='0/0 0.5/0.47 1/0.97':g='0/0 0.5/0.51 1/1':b='0/0 0.5/0.54 1/1',eq=contrast=1.13:saturation=1.155:gamma=1.03,unsharp=13:13:0.55:5:5:0.0,cas=strength=0.54"
# vipfx CC #1 (CC + SHAKE #1 L3-L13): rich shadow depth (-0.70 subtract @ 0.44) + soft-light satvib(+0.285, vib=1.37) + highlightshadow(1.06, 1.14) + cool cyan-blue balance
VIPFX_CC1_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0 0.10/0.075 0.48/0.51 0.84/0.91 1/1':r='0/0 0.5/0.485 1/0.98':g='0/0 0.5/0.505 1/1':b='0/0 0.5/0.535 1/1',eq=contrast=1.14:saturation=1.22:gamma=1.05,unsharp=13:13:0.55:5:5:0.0,cas=strength=0.52"
# vipfx CC #2 (CC + SHAKE #2 L3-L9): warm colortemperature(6.30) + crisp sharpen(1.0, r=1.5) + highlights lift + cool shadow contrast
VIPFX_CC2_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0 0.10/0.08 0.50/0.53 0.80/0.92 1/1':r='0/0 0.5/0.52 1/1':g='0/0 0.5/0.505 1/1':b='0/0 0.5/0.48 1/0.97',eq=contrast=1.13:saturation=1.12:gamma=1.04,unsharp=9:9:0.75:5:5:0.0,cas=strength=0.60"
# Speed Edits CC 1 (footage/packs/speededits/cc.xml + limes.mp4 proof in out/neon9/cc/):
# L1 highlightshadow(1.19, 0.88) + L2 grayscale soft-light S-curve + neutral daylight trim + crisp clarity + 1px RGB fringe + vignette
SE_CC1_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0.018 0.08/0.052 0.25/0.225 0.50/0.525 0.78/0.835 0.92/0.945 1/1':r='0/0 0.50/0.490 1/0.992':b='0/0 0.50/0.510 1/1.000',eq=contrast=1.08:saturation=0.92:gamma=1.02,unsharp=9:9:0.85:5:5:0.0,cas=strength=0.65,rgbashift=rh=-1:bh=1,vignette=angle=0.38:mode=forward"
# Speed Edits CC 2: cool cyan-blue L1 (#00b9ff) + cool teal L2 colorize(-123.2 deg) soft-light + satvib(+0.155) + crisp clarity
SE_CC2_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0.018 0.08/0.055 0.25/0.230 0.50/0.515 0.78/0.820 0.92/0.935 1/1':r='0/0 0.50/0.468 1/0.965':g='0/0 0.50/0.506 1/1.000':b='0/0 0.50/0.548 1/1.000',eq=contrast=1.09:saturation=1.10:gamma=1.02,unsharp=9:9:0.82:5:5:0.0,cas=strength=0.62,rgbashift=rh=-1:bh=1,vignette=angle=0.38:mode=forward"
# Speed Edits CC 3: grayscale soft-light + L6 satvib(-0.33) moody desaturated storytelling grade
SE_CC3_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0.018 0.08/0.052 0.25/0.225 0.50/0.515 0.78/0.815 0.92/0.935 1/1',eq=contrast=1.08:saturation=0.63:gamma=1.01,unsharp=9:9:0.78:5:5:0.0,cas=strength=0.60,vignette=angle=0.42:mode=forward"

GRADES = dict(deagzzz=DEAGZZZ_GRADE, poori_cc1=POORI_CC1_GRADE, poori_cc2=POORI_CC2_GRADE, vipfx_cc1=VIPFX_CC1_GRADE,
              vipfx_cc2=VIPFX_CC2_GRADE, se_cc1=SE_CC1_GRADE, se_cc2=SE_CC2_GRADE, se_cc3=SE_CC3_GRADE)
