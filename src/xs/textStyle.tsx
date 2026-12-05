// deagzzzshorts Pass 2 caption look (LEMON MILK Bold / Bold Italic + Rubik Bold/ExtraBold/Black + Luckiest Guy),
// reverse-engineered at 60 fps from tutorial.mp4 + 7 top @deagzzzshorts videos (short1-7):
//   1 back   : AE 2-tier black drop shadow (tight 135° dist 10 soft 8 + wide ambient dist 0 soft 200) + Deep Glow 3
//   2 fill   : AE S_Gradient vertical (180deg) + Bevel Alpha 2 top specular rim (Edge 4, Angle 0°), OR red+4px white stroke, OR hollow 4px white stroke
//   3 shine  : Dual-layer slanted moving white light streaks/glints INSIDE colored letters (measured 60fps on short1, short5, short7)
import React from 'react';
import {measureText} from '@remotion/layout-utils';
import {
  buildDeepGlowShadows,
  buildEdgeGlowShadows,
  buildSeDeepGlowShadows,
  EASE_DISPLACE,
  EASE_STRIPES,
  lerp,
  PooriTextPresetId,
  samplePooriRainbow,
  sampleVipfxRainbow,
  SeTextPresetId,
  TextPresetId,
  VipfxTextPresetId,
} from './pooriMath';

export type {PooriTextPresetId, VipfxTextPresetId, SeTextPresetId, TextPresetId};
export type XSFontPreset = 'lemonmilk' | 'lemonmilk_medium' | 'lemonmilk_regular' | 'lemonmilk_light' | 'rubik' | 'rubik_black' | 'luckiest';

export type PooriSpec = {
  id: TextPresetId;
  family: string;
  weight: number;
  italic: boolean;
  skewDeg?: number;
  tracking0: number;
  tracking1: number;
  defaultColor: string;
  grad?: [string, string, number]; // [topHex, botHex, angleDeg]
  strokePx?: number;
  strokeColor?: string;
  bevelColor?: string;
  bevelStrength?: number;
  bevelAngle?: number;
  glowMode: 'deepglow2' | 'edgeglow2' | 'se_deepglow';
  dgStrength?: number;
  dgOAlpha?: number;
  dg2?: {strength: number; rrr: number};
  eg1?: number;
  eg2?: number;
  seGlowBoost?: number;
  dsX: number;
  dsY: number;
  dsBlur: number;
  dsAlpha: number;
  layerShadowSize: number;
  layerShadowOff?: [number, number];
  stripes?: boolean;     // L41 / vipfx L1 exact 135° white moving shine
  rainbow14?: boolean;   // poori L42 exact 14-stop solidcolor cycle
  rainbow9?: boolean;    // vipfx L3 exact 9-stop solidcolor cycle
  fireTurb?: boolean;    // poori L44 / vipfx L6 turbulence2 #ea1900 <-> #ffffff magma
  ridges?: [string, string]; // speededits text_anim.xml Group 2 ridges2 metallic shimmer
  wipeReveal?: boolean;  // speededits text_anim.xml L6 wipe2 feathered L->R reveal
  waveWarp?: boolean;    // poori L40 / vipfx L5 / se_text2 wavewarp2
  displace?: boolean;    // poori L39 randomdisplace + motionblur4
};

export const POORI_TEXT_PRESETS: Record<TextPresetId, PooriSpec> = {
  // L41 (18.033-20.048s): LEMONMILK-BoldItalic + 2x smoothbevel + stripes(135°, w=0.04, smooth=0.015, phase 1.19->0.84) + 2x edgeglow(0.33,0.81) + dropshadow(5,2)
  // Default shine color calibrated to deagzzz bright yellow (#fdf418, short1 "RKO ON THE TABLE!"); pass color='orange' or '#ff8e00' for pack orange option
  poori_text: {
    id: 'poori_text', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.03, tracking1: 0.09, defaultColor: '#fdf418',
    bevelColor: '#ffffff', bevelStrength: 0.56, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.33, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.78, layerShadowSize: 33,
    stripes: true,
  },
  poori_text_shine: {
    id: 'poori_text_shine', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.03, tracking1: 0.09, defaultColor: '#fdf418',
    bevelColor: '#ffffff', bevelStrength: 0.58, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.33, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.78, layerShadowSize: 33,
    stripes: true,
  },
  // Group 1 L7 ("+999 AURA"): LEMONMILK-BoldItalic + gradient(#fae965->#dc7d00) + smoothbevelnew(r=6,45°) + dropshadow(2.6,4.5) + layerShadow(70) + deepglow2(0.675,1.84) + deepglow(0.24,1.11)
  poori_text_gold_aura: {
    id: 'poori_text_gold_aura', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.04, tracking1: 0.04, defaultColor: '#fae965',
    grad: ['#fae965', '#dc7d00', 180],
    bevelColor: '#ffffff', bevelStrength: 0.48, bevelAngle: 145,
    glowMode: 'deepglow2', dgStrength: 0.675, dgOAlpha: 1.84, dg2: {strength: 0.24, rrr: 1.11},
    dsX: 3, dsY: 5, dsBlur: 6, dsAlpha: 0.96, layerShadowSize: 70,
    stripes: true,
  },
  // Group 2 L10 (“W SPEED”): LEMONMILK-BoldItalic + #00ff00 + 3px white stroke + dropshadow(2,5) + deepglow2(0.76,1.60) + deepglow(0.415,1.11)
  poori_text_green_stroke: {
    id: 'poori_text_green_stroke', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.04, tracking1: 0.04, defaultColor: '#00ff00',
    strokePx: 3.4, strokeColor: '#ffffff',
    glowMode: 'deepglow2', dgStrength: 0.76, dgOAlpha: 1.60, dg2: {strength: 0.415, rrr: 1.11},
    dsX: 2, dsY: 5, dsBlur: 5, dsAlpha: 0.95, layerShadowSize: 38,
    stripes: true,
  },
  // L39 (13.850-15.865s): LEMONMILK-BoldItalic + gradient(#c79d74->#ff5200) + smoothbevelnew(r=5,21°) + dropshadow(2,1) + deepglow2(0.26,1.32) + randomdisplace(50->0) + motionblur4(1.9->0)
  poori_text_orange: {
    id: 'poori_text_orange', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.09, tracking1: 0.09, defaultColor: '#ff5200',
    grad: ['#e8c199', '#ff5200', 180],
    bevelColor: '#ffffff', bevelStrength: 0.45, bevelAngle: 155,
    glowMode: 'deepglow2', dgStrength: 0.26, dgOAlpha: 1.32,
    dsX: 2, dsY: 2, dsBlur: 4, dsAlpha: 0.95, layerShadowSize: 33,
    displace: true,
  },
  // L40 (15.950-17.965s): LEMONMILK-Medium + gradient(#ffffff->#b60064) + smoothbevel(r=2,125°) + 2x edgeglow(0.19,0.81) + dropshadow(5,2) + wavewarp2 + fractalwarp4
  poori_text_wave_pink: {
    id: 'poori_text_wave_pink', family: 'LemonMilkBold', weight: 700, italic: false,
    tracking0: 0.01, tracking1: 0.08, defaultColor: '#b60064',
    grad: ['#ffffff', '#b60064', 180],
    bevelColor: '#ffffff', bevelStrength: 0.42, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.65, layerShadowSize: 33,
    waveWarp: true,
  },
  // L42 (20.200-22.416s): LEMONMILK-Medium + skew -10° + 14-stop solidcolor rainbow + smoothbevel(r=6,#ffe400) + 2x edgeglow(0.19,0.81) + dropshadow(5,2) + layerShadow(43, off=9.6,12)
  poori_text_rainbow: {
    id: 'poori_text_rainbow', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: -10,
    tracking0: 0.00, tracking1: 0.08, defaultColor: '#ff8f00',
    bevelColor: '#ffe400', bevelStrength: 0.50, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.65, layerShadowSize: 43, layerShadowOff: [9.6, 12],
    rainbow14: true,
  },
  // L43 (22.600-24.615s): LEMONMILK-Bold + gradient(#ecb0d4->#ff3ce0) + smoothbevelnew(r=4,45°) + dropshadow(2,1) + deepglow2(0.26,1.32)
  poori_text_pink: {
    id: 'poori_text_pink', family: 'LemonMilkBold', weight: 700, italic: false,
    tracking0: 0.00, tracking1: 0.09, defaultColor: '#ff3ce0',
    grad: ['#ecb0d4', '#ff3ce0', 180],
    bevelColor: '#ffffff', bevelStrength: 0.44, bevelAngle: 145,
    glowMode: 'deepglow2', dgStrength: 0.26, dgOAlpha: 1.32,
    dsX: 2, dsY: 2, dsBlur: 4, dsAlpha: 0.95, layerShadowSize: 33,
    stripes: true,
  },
  // L44 (24.683-26.849s): LEMONMILK-Medium + skew -10° + turbulence2(#ea1900<->#ffffff, sc=2.42, evo 1.17->4.49) + 2x edgeglow(0.19,0.81) + dropshadow(5,2,a=0.72) + layerShadow(39)
  poori_text_fire: {
    id: 'poori_text_fire', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: -10,
    tracking0: 0.01, tracking1: 0.10, defaultColor: '#ea1900',
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.72, layerShadowSize: 39, layerShadowOff: [9.6, 12],
    fireTurb: true,
  },
  // L45 (27.016-29.031s): LEMONMILK-BoldItalic + #0084ff + dropshadow(2,1) + deepglow2(0.26,1.32) + elastic spring pop
  poori_text_blue_pop: {
    id: 'poori_text_blue_pop', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.04, tracking1: 0.04, defaultColor: '#0084ff',
    glowMode: 'deepglow2', dgStrength: 0.26, dgOAlpha: 1.32,
    dsX: 2, dsY: 2, dsBlur: 4, dsAlpha: 0.95, layerShadowSize: 33,
    stripes: true,
  },
  // L46 (29.200-31.215s): LEMONMILK-Bold + #ff0000 + 3px white stroke + dropshadow(2,1) + deepglow2(0.26,1.32) + expanding tracking(-0.01->0.10)
  poori_text_red_stroke: {
    id: 'poori_text_red_stroke', family: 'LemonMilkBold', weight: 700, italic: false,
    tracking0: -0.01, tracking1: 0.10, defaultColor: '#ff0000',
    strokePx: 3.4, strokeColor: '#ffffff',
    glowMode: 'deepglow2', dgStrength: 0.26, dgOAlpha: 1.32,
    dsX: 2, dsY: 2, dsBlur: 4, dsAlpha: 0.95, layerShadowSize: 33,
    stripes: true,
  },

  // =========================================================================
  // vipfx IshowSpeed Editing Pack Text Presets (Texts like deadzzzshorts XML)
  // =========================================================================
  // Texts L1 ("Scale Up/Down Text") & CC+SHAKE #1 L19 ("AURA"):
  // LEMONMILK-MediumItalic + skew -6° + 2x smoothbevel(r=4,6) + 135° stripes moving shine + 2x edgeglow(0.19,0.81) + dropshadow(5,2) + layerShadow(61)
  vipfx_text: {
    // Team task 8 QA vs out/team/A/text/*_4x.png: deagzzz captions are UPRIGHT LEMON MILK Bold (white words) with only the
    // colored ':italic' words in BoldItalic (the font's own ~11° slant, no extra skew) and wide ~0.06em tracking.
    id: 'vipfx_text', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: 0,
    tracking0: 0.06, tracking1: 0.06, defaultColor: '#fdf418',
    bevelColor: '#ffffff', bevelStrength: 0.54, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.72, layerShadowSize: 61, layerShadowOff: [9.6, 12],
    stripes: true,
  },
  vipfx_text_scale: {
    // Action callouts (*CHEF WALKS UP*, *KAI CENAT FIRST*): BoldItalic only, no extra skew (Team task 8 QA)
    id: 'vipfx_text_scale', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.06, tracking1: 0.06, defaultColor: '#fdf418',
    bevelColor: '#ffff00', bevelStrength: 0.58, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.72, layerShadowSize: 61, layerShadowOff: [9.6, 12],
    stripes: true,
  },
  // Texts L0 ("Pop Up Text Effect"): LEMONMILK-Medium + #0092c7 cyan-blue + smoothbevel(r=6, white) + 2x edgeglow(0.19,0.81) + elastic(0.358, 1, 0, 0.564)
  vipfx_text_popup: {
    id: 'vipfx_text_popup', family: 'LemonMilkBold', weight: 700, italic: false,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#0092c7',
    bevelColor: '#ffffff', bevelStrength: 0.52, bevelAngle: 135,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.68, layerShadowSize: 36,
    stripes: true,
  },
  // Texts L2 ("FADE IN/OUT TEXT"): LEMONMILK-MediumItalic + #cd2d00 + smoothbevel(r=4,#ff9400) + 2x edgeglow(0.19,0.81) + tracking 0.01->0.06
  vipfx_text_fade: {
    id: 'vipfx_text_fade', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.01, tracking1: 0.06, defaultColor: '#cd2d00',
    bevelColor: '#ff9400', bevelStrength: 0.52, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.68, layerShadowSize: 40, layerShadowOff: [9.6, 12],
    stripes: true,
  },
  // Texts L3 ("COLOR CHANGE TEXT"): LEMONMILK-LightItalic + skew -10° + 9-stop solidcolor cycle + smoothbevel(r=6,#ffe400) + 2x edgeglow(0.19,0.81)
  vipfx_text_colorchange: {
    id: 'vipfx_text_colorchange', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: -10,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#ff8f00',
    bevelColor: '#ffe400', bevelStrength: 0.50, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.68, layerShadowSize: 43, layerShadowOff: [9.6, 12],
    rainbow9: true,
  },
  // Texts L4 ("MONEY POP-UP TEXT"): LEMONMILK-MediumItalic + #ff00ff (overrideable e.g. green) + double smoothbevel(white/#ffe400) + edgeglow(0.41,0.81) + dropshadow(7,2,a=0.84)
  vipfx_text_money: {
    id: 'vipfx_text_money', family: 'LemonMilkBold', weight: 700, italic: true,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#ff00ff',
    bevelColor: '#ffffff', bevelStrength: 0.56, bevelAngle: 130,
    glowMode: 'edgeglow2', eg1: 0.41, eg2: 0.81,
    dsX: 7, dsY: 2, dsBlur: 5, dsAlpha: 0.84, layerShadowSize: 38, layerShadowOff: [9.6, 12],
    stripes: true,
  },
  // Texts L5 ("*MOMENT OF RELEASTION*"): LEMONMILK-Medium + skew -10° + gradient(#ffffff->#3d4cf5) + smoothbevel(r=2) + 2x edgeglow + wavewarp2 + fractalwarp4
  vipfx_text_realization: {
    id: 'vipfx_text_realization', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: -10,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#3d4cf5',
    grad: ['#ffffff', '#3d4cf5', 180],
    bevelColor: '#ffffff', bevelStrength: 0.44, bevelAngle: 125,
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.68, layerShadowSize: 36, layerShadowOff: [9.6, 12],
    waveWarp: true,
  },
  // Texts L6 ("TEXTURE TEXT"): LEMONMILK-RegularItalic + skew -10° + turbulence2(#ea1900<->#fff, evo 1.17->3.01) + 2x edgeglow(0.19,0.81) + dropshadow(5,2,a=0.72)
  vipfx_text_texture: {
    id: 'vipfx_text_texture', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: -10,
    tracking0: 0.05, tracking1: 0.05, defaultColor: '#ea1900',
    glowMode: 'edgeglow2', eg1: 0.19, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.72, layerShadowSize: 39, layerShadowOff: [9.6, 12],
    fireTurb: true,
  },
  // Texts L7 Group 1 ("STROKE TEXT"): LEMONMILK-Medium + skew -10° + #ff0000 fill + 2.5px centered white stroke + edgeglow(0.42,0.81) + dropshadow(5,2)
  vipfx_text_stroke: {
    id: 'vipfx_text_stroke', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: -10,
    tracking0: 0.04, tracking1: 0.04, defaultColor: '#ff0000',
    strokePx: 2.9, strokeColor: '#ffffff',
    glowMode: 'edgeglow2', eg1: 0.42, eg2: 0.81,
    dsX: 5, dsY: 2, dsBlur: 4, dsAlpha: 0.70, layerShadowSize: 36, layerShadowOff: [9.6, 12],
    stripes: true,
  },

  // =========================================================================
  // Speed Edits Pack Text Presets (footage/packs/speededits/text_anim.xml)
  // SmoothBevel(r=6) + 6x deepglow2 (NO diagonal stripes) + soft dropshadow
  // =========================================================================
  // se_text1 (Group 1 0.00-2.42s): default Limes/Speed Edits captions, crisp 0.03em tracking, 6x deepglow2
  se_text1: {
    id: 'se_text1', family: 'LemonMilkBold', weight: 700, italic: false, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#ffffff',
    bevelColor: '#ffffff', bevelStrength: 0.44, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.0,
    dsX: 3, dsY: 4, dsBlur: 7, dsAlpha: 0.72, layerShadowSize: 28,
  },
  // se_text2 (Group & Mask 1 2.38-5.48s): intense crimson #be000a + wavewarp2(m1=20, m2=0.6) + 6x deepglow2
  se_text2: {
    id: 'se_text2', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#be000a',
    bevelColor: '#ffffff', bevelStrength: 0.42, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.15,
    dsX: 3, dsY: 4, dsBlur: 8, dsAlpha: 0.76, layerShadowSize: 32,
    waveWarp: true,
  },
  // se_text3 (Group 2 5.48-10.55s): ridges2 metallic gold (#fff <-> #ffd300) / cyan (#fff <-> #00a5e3) shimmer + 6x deepglow2
  se_text3: {
    id: 'se_text3', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#ffd300',
    bevelColor: '#df9041', bevelStrength: 0.50, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.10,
    dsX: 3, dsY: 4, dsBlur: 7, dsAlpha: 0.74, layerShadowSize: 30,
    ridges: ['#ffffff', '#ffd300'],
  },
  // se_text4 (Group 1 10.55-12.97s): vivid crimson #be000a + 3.5px white stroke + boosted deepglow2(strength=2.0)
  se_text4: {
    id: 'se_text4', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#be000a',
    strokePx: 3.5, strokeColor: '#ffffff',
    bevelColor: '#ffffff', bevelStrength: 0.46, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.32,
    dsX: 3, dsY: 4, dsBlur: 8, dsAlpha: 0.80, layerShadowSize: 34,
  },
  // se_text5 (Layer 6 12.97-15.68s): *ASTERISK ACTION* left-to-right feathered wipe2(feather=9.1) + smoothbevel + 6x deepglow2
  se_text5: {
    id: 'se_text5', family: 'LemonMilkBold', weight: 700, italic: true, skewDeg: 0,
    tracking0: 0.03, tracking1: 0.03, defaultColor: '#fdf418',
    bevelColor: '#ffffff', bevelStrength: 0.48, bevelAngle: 180,
    glowMode: 'se_deepglow', seGlowBoost: 1.08,
    dsX: 3, dsY: 4, dsBlur: 7, dsAlpha: 0.74, layerShadowSize: 30,
    wipeReveal: true,
  },
};

export const isPooriTextPreset = (p?: string): p is TextPresetId =>
  Boolean(p && Object.prototype.hasOwnProperty.call(POORI_TEXT_PRESETS, p));

export type XSStyle = {
  family: string; size: number; weight: number; tracking: number; gap: number;
  edge: number; edgeDark: number;                      // legacy fields kept for backward compat (0 = no dark outline)
  dx: number; dy: number; blur: number; shadowAlpha: number;
  ambientBlur: number; ambientAlpha: number;           // AE Drop Shadow wide dark backing halo (Softness 200, Opacity 85%)
  glow: number; glowAlpha: number; glow2: number; glow2Alpha: number;
  shade: number;                                       // optional subtle bottom darkening
  bevel: number;                                       // AE Bevel Alpha 2 top-edge specular rim (0..1)
  shine: number; shinePeriod: number; shineWidth: number; shineSpeed: number; shineAngle?: number;
  letterLight: number; letterAngle: number;            // vertical S_Gradient: top lightness mix & angle (180 = top-to-bottom)
  strokeWidth: number;                                 // signature white-stroked emphasis width (AE Stroke Over Fill = 4 px)
  colors: Record<string, string>;
};

export const XS_DEFAULT: XSStyle = {
  family: 'LemonMilkBold', size: 70, weight: 700, tracking: 0.06, gap: 0.30,
  edge: 0, edgeDark: 0.2, dx: 6, dy: 6, blur: 9, shadowAlpha: 0.96,
  ambientBlur: 48, ambientAlpha: 0.90,
  glow: 14, glowAlpha: 0.98, glow2: 34, glow2Alpha: 0.78, shade: 0.0,
  bevel: 0.34,
  // Pass 3 replica-calibrated (60fps short1/short5/short7): fast glossy slanted white glints moving strictly inside colored letters
  shine: 0.95, shinePeriod: 340, shineWidth: 0.30, shineSpeed: 215, shineAngle: 106,
  letterLight: 0.14, letterAngle: 180,
  strokeWidth: 3.6,
  colors: {
    white: '#ffffff',
    red: '#ff1f14',
    green: '#16f014',
    yellow: '#f6e00e',
    cyan: '#24eeff',
    pink: '#ff48ec',
    orange: '#ff7816',
    outline: '#e62c34',
    hollow: '#141418',
  },
};

export const resolveFont = (preset?: string, baseStyle: XSStyle = XS_DEFAULT): XSStyle => {
  if (!preset || preset === 'lemonmilk') return baseStyle;
  // Task 8: deagzzz text is LEMON MILK Bold / BoldItalic only. The thin weights are aliased to Bold so a preset can never go skinny again.
  if (preset === 'lemonmilk_medium' || preset === 'lemonmilk_regular' || preset === 'lemonmilk_light') return baseStyle;
  if (preset === 'rubik') return {...baseStyle, family: 'Rubik', weight: 700, tracking: 0.06};
  if (preset === 'rubik_black') return {...baseStyle, family: 'Rubik', weight: 900, tracking: 0.03};
  if (preset === 'luckiest') return {...baseStyle, family: 'LuckiestGuy', weight: 400, tracking: 0.05};
  // deagzzz multi-font: Montserrat ExtraBold ('I NEED A GREEN APPLE', '*SCAMMED HIMSELF*'), Fredoka for reaction marks ('???')
  if (preset === 'montserrat') return {...baseStyle, family: 'Montserrat', weight: 800, tracking: 0.04};
  if (preset === 'fredoka') return {...baseStyle, family: 'Fredoka', weight: 700, tracking: 0.04};
  if (preset === 'poppins') return {...baseStyle, family: 'Poppins', weight: 800, tracking: 0.02};
  if (preset === 'baloo') return {...baseStyle, family: 'Baloo2', weight: 800, tracking: 0.03};
  return {...baseStyle, family: preset};
};

// Resolve XSStyle overrides for any Poori, Vipfx, or Speed Edits text preset (preserves explicit custom font like Montserrat/Fredoka)
export const resolvePooriStyle = (presetId: TextPresetId, baseStyle: XSStyle = XS_DEFAULT, t = 0, dur = 2.015): XSStyle => {
  const sp = POORI_TEXT_PRESETS[presetId];
  const p = Math.max(0, Math.min(1, t / Math.max(0.2, dur)));
  const tracking = lerp(sp.tracking0, sp.tracking1, p);
  const customFont = baseStyle.family !== XS_DEFAULT.family;
  return {
    ...baseStyle,
    family: customFont ? baseStyle.family : sp.family,
    weight: customFont ? baseStyle.weight : sp.weight,
    tracking,
    dx: sp.dsX,
    dy: sp.dsY,
    blur: sp.dsBlur,
    shadowAlpha: sp.dsAlpha,
    ambientBlur: sp.layerShadowSize,
    strokeWidth: sp.strokePx ?? baseStyle.strokeWidth,
  };
};

const rgb = (hex: string): [number, number, number] => [
  parseInt(hex.slice(1, 3), 16),
  parseInt(hex.slice(3, 5), 16),
  parseInt(hex.slice(5, 7), 16),
];
const mix = (c: number[], w: number[], k: number) => c.map((v, i) => Math.round(v + (w[i] - v) * k));
const css = (c: number[], a = 1) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;

// Exact Alight Motion Layer 41 `stripes` effect:
// angle=135°, amount=0.50 (period ~2x tile = 440px), width=0.04 (4% core), smoothing=0.015 (soft feather),
// color=#ffffff, phase animated 1.19 -> 0.84 with cubicBezier(0.0, 0.0, 0.49479166, 1.0)
export const pooriStripesMask = (t: number, dur = 2.015, seed = 0): React.CSSProperties => {
  const period = 420;
  const cycleT = ((t % Math.max(0.6, dur)) + Math.max(0.6, dur)) % Math.max(0.6, dur);
  const p = cycleT / Math.max(0.6, dur);
  const phase = lerp(1.19, 0.84, EASE_STRIPES(p));
  // width=0.04 -> ~5.5% bright core + smoothing=0.015 -> ~11% smooth feather shoulder on each side
  const core = 5.5;
  const feather = 13.5;
  const m = `linear-gradient(135deg, transparent ${50 - core - feather}%, rgba(0,0,0,0.32) ${50 - core - feather * 0.45}%, rgba(0,0,0,0.96) ${50 - core}%, rgba(0,0,0,1.0) 50%, rgba(0,0,0,0.96) ${50 + core}%, rgba(0,0,0,0.32) ${50 + core + feather * 0.45}%, transparent ${50 + core + feather}%)`;
  const x = (phase * period + seed * 97) % period;
  const sz = `${period}px 100%`;
  return {
    WebkitMaskImage: m,
    maskImage: m,
    WebkitMaskSize: sz,
    maskSize: sz,
    WebkitMaskRepeat: 'repeat-x',
    maskRepeat: 'repeat-x',
    WebkitMaskPosition: `${x.toFixed(1)}px 0`,
    maskPosition: `${x.toFixed(1)}px 0`,
  };
};

const pooriColorHex = (raw: string, st: XSStyle, sp: PooriSpec): {hex: string; tok: ReturnType<typeof parseToken>} => {
  const tok = parseToken(raw, st);
  const base0 = raw.split(':')[0];
  if (base0 === 'yellow') return {hex: '#fdf418', tok: {...tok, col: '#fdf418'}};
  // explicit 'white' words (speech captions) stay white under every preset, like the refs; untagged words take the preset colour
  const keepWhite = base0 === 'white' || sp.id === 'poori_text' || sp.id === 'vipfx_text' || sp.id === 'se_text1' || sp.id === 'se_text5';
  const hex = isWhite(tok.col) && !keepWhite ? sp.defaultColor : tok.col;
  return {hex, tok};
};

// Back layer for Poori, Vipfx & Speed Edits presets: exact dropshadow + layerShadow + Deep Glow / SE 6x Deep Glow / Double Edge Glow
const pooriBackStyle = (
  c: string,
  sp: PooriSpec,
  st: XSStyle,
  t: number,
  forceItalic: boolean,
  forceOutline: boolean,
  glowOverride?: string,
): React.CSSProperties => {
  const {hex: resolvedHex, tok} = pooriColorHex(c, st, sp);
  const effectiveHex = sp.rainbow14
    ? samplePooriRainbow(t)
    : sp.rainbow9
      ? sampleVipfxRainbow(t)
      : sp.fireTurb
        ? '#ea1900'
        : resolvedHex;
  const rgbc = rgb(effectiveHex);
  const white = isWhite(effectiveHex);
  const italic = forceItalic || tok.italic || sp.italic;
  const outline = forceOutline || tok.outline || Boolean(sp.strokePx);
  const hollow = tok.hollow;
  const glowRgb: [number, number, number] = glowOverride
    ? rgb(parseToken(glowOverride, st).col)
    : (white || hollow)
      ? [255, 255, 255]
      : rgbc;

  const offX = sp.layerShadowOff ? sp.layerShadowOff[0] : 0;
  const offY = sp.layerShadowOff ? sp.layerShadowOff[1] : 2;
  const shadows: string[] = [
    `${sp.dsX}px ${sp.dsY}px ${sp.dsBlur}px rgba(0,0,0,${Math.min(1, sp.dsAlpha).toFixed(2)})`,
    `${offX}px ${offY}px ${sp.layerShadowSize}px rgba(0,0,0,0.85)`,
  ];

  if (sp.glowMode === 'se_deepglow') {
    shadows.push(
      ...buildSeDeepGlowShadows(glowRgb, {
        boost: sp.seGlowBoost ?? 1.0,
        isWhite: !glowOverride && (white || hollow),
      }),
    );
  } else if (sp.glowMode === 'deepglow2') {
    const sc = !glowOverride && (white || hollow) ? 0.55 : 1.0;
    shadows.push(
      ...buildDeepGlowShadows(glowRgb, {
        strength: (sp.dgStrength ?? 0.26) * sc,
        oalpha: !glowOverride && (white || hollow) ? 0.55 : (sp.dgOAlpha ?? 1.32),
        deepglow2nd: !glowOverride && (white || hollow) ? undefined : sp.dg2,
      }),
    );
  } else {
    const cleanOutline = tok.outline && !hollow && !sp.strokePx; // deagzzz red_outline: clean white border, no colored halo
    const mult = !glowOverride && (white || hollow) ? 0.42 : cleanOutline ? 0.18 : 1.0;
    shadows.push(...buildEdgeGlowShadows(glowRgb, (sp.eg1 ?? 0.19) * mult, (sp.eg2 ?? 0.81) * mult, 1.5));
  }

  const sw = sp.strokePx ?? st.strokeWidth;
  // red_outline / white_outline / se_text4: crisp WHITE outer border around solid fill
  const stroke = outline
    ? `${hollow ? sw : sw * 2}px ${hollow || sp.strokeColor || (tok.outline && !sp.strokePx) ? (sp.strokeColor ?? 'rgba(255,255,255,0.95)') : css(glowRgb, 0.92)}`
    : undefined;

  return {
    ...base(st, effectiveHex, italic),
    color: hollow ? 'rgba(0,0,0,0.34)' : effectiveHex,
    WebkitTextStroke: stroke,
    paintOrder: 'stroke fill',
    textShadow: shadows.join(', '),
    filter: !glowOverride && (white || hollow)
      ? 'drop-shadow(0 0 10px rgba(255,255,255,0.34))'
      : (tok.outline && !sp.strokePx && !glowOverride && sp.glowMode !== 'se_deepglow')
      ? 'drop-shadow(0 4px 8px rgba(0,0,0,0.6))'
      : `drop-shadow(0 0 ${sp.glowMode === 'se_deepglow' ? 18 : sp.glowMode === 'deepglow2' ? Math.round(24 * (sp.dgStrength ?? 0.3) + 10) : 16}px ${css(glowRgb, 0.62)})`,
  };
};

// Fill layer for Poori presets: exact gradientoverlay2 + smoothbevel specular rim, 14-stop rainbow, or turbulence2 magma
const pooriFillStyle = (
  c: string,
  sp: PooriSpec,
  st: XSStyle,
  t: number,
  forceItalic: boolean,
  forceOutline: boolean,
): React.CSSProperties => {
  const tok = parseToken(c, st);
  const italic = forceItalic || tok.italic || sp.italic;
  const outline = forceOutline || tok.outline || Boolean(sp.strokePx);
  if (tok.hollow) {
    return {...base(st, 'rgba(0,0,0,0.34)', italic), color: 'rgba(0,0,0,0.34)'};
  }
  if (sp.fireTurb) {
    // Layer 44 turbulence2 (#ea1900 <-> #ffffff, scale=2.42, evolution: 1.17 -> 4.49)
    const evo = 1.17 + (t * 1.53) % 3.32;
    const p1 = 18 + 14 * Math.sin(evo * 2.1);
    const p2 = 52 + 16 * Math.cos(evo * 1.7 + 1.1);
    const p3 = 82 + 10 * Math.sin(evo * 2.7 + 2.3);
    return {
      ...base(st, '#ea1900', italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(${148 + 14 * Math.sin(evo)}deg, #ea1900 0%, #ff4e1a ${Math.max(5, p1 - 12)}%, #ffffff ${p1}%, #ff2a00 ${p2 - 14}%, #fff5eb ${p2}%, #ea1900 ${Math.min(95, p3)}%, #ffffff 100%)`,
      backgroundSize: '180% 180%',
      backgroundPosition: `${((evo * 38) % 100).toFixed(1)}% ${((evo * 24) % 100).toFixed(1)}%`,
    };
  }
  if (sp.rainbow14 || sp.rainbow9) {
    const col = sp.rainbow9 ? sampleVipfxRainbow(t) : samplePooriRainbow(t);
    const rgbc = rgb(col);
    const bev = sp.bevelColor ? rgb(sp.bevelColor) : [255, 255, 255];
    const rim = mix(rgbc, bev, sp.bevelStrength ?? 0.50);
    const deep = mix(rgbc, [0, 0, 0], 0.14);
    return {
      ...base(st, col, italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(${sp.bevelAngle ?? 125}deg, ${css(rim)} 0%, ${css(rgbc)} 26%, ${css(rgbc)} 72%, ${css(deep)} 100%)`,
    };
  }
  if (sp.ridges) {
    // Speed Edits text_anim.xml Group 2 ridges2: metallic specular shimmer between white & gold/cyan (or word's color)
    const {hex: wHex} = pooriColorHex(c, st, sp);
    const c2 = isWhite(wHex) ? sp.ridges[1] : wHex;
    const c2rgb = rgb(c2);
    const c1rgb = rgb(sp.ridges[0]);
    const mid = mix(c2rgb, c1rgb, 0.45);
    const shift = (t * 28) % 100;
    return {
      ...base(st, c2, italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(125deg, ${css(c2rgb)} 0%, ${css(c1rgb)} 24%, ${css(mid)} 42%, ${css(c2rgb)} 60%, ${css(c1rgb)} 82%, ${css(c2rgb)} 100%)`,
      backgroundSize: '190% 190%',
      backgroundPosition: `${shift.toFixed(1)}% 50%`,
    };
  }
  // If the preset has a signature 2-stop gradientoverlay2 and the word isn't overridden to white/another color
  const usePresetGrad = Boolean(sp.grad) && (sp.id !== 'poori_text' && sp.id !== 'vipfx_text' && (isWhite(tok.col) || tok.col.toLowerCase() === sp.defaultColor.toLowerCase()));
  if (usePresetGrad && sp.grad) {
    const [topHex, botHex, ang] = sp.grad;
    const topC = rgb(topHex);
    const botC = rgb(botHex);
    const bev = sp.bevelColor ? rgb(sp.bevelColor) : [255, 255, 255];
    const rim = mix(topC, bev, sp.bevelStrength ?? 0.45);
    return {
      ...base(st, topHex, italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(${ang}deg, ${css(rim)} 0%, ${css(topC)} 16%, ${css(botC)} 100%)`,
    };
  }
  const {hex: col} = pooriColorHex(c, st, sp);
  const rgbc = rgb(col);
  const white = isWhite(col);
  if (outline && (!sp.bevelColor || (tok.outline && !sp.strokePx))) {
    const topC = mix(rgbc, [255, 225, 225], 0.14);
    const botC = mix(rgbc, [0, 0, 0], 0.12);
    return {
      ...base(st, col, italic),
      color: 'transparent',
      WebkitBackgroundClip: 'text',
      backgroundClip: 'text',
      backgroundImage: `linear-gradient(180deg, ${css(topC)} 0%, ${css(rgbc)} 45%, ${css(botC)} 100%)`,
    };
  }
  const bevRgb = sp.bevelColor && !white ? rgb(sp.bevelColor) : [255, 255, 255];
  const rim = white ? [255, 255, 255] : mix(rgbc, bevRgb, sp.bevelStrength ?? 0.48);
  const lite = white ? [255, 255, 255] : mix(rgbc, [255, 255, 255], 0.16);
  const deep = white ? [232, 236, 242] : mix(rgbc, [0, 0, 0], 0.14);
  return {
    ...base(st, col, italic),
    color: 'transparent',
    WebkitBackgroundClip: 'text',
    backgroundClip: 'text',
    backgroundImage: `linear-gradient(${sp.bevelAngle ?? 135}deg, ${css(rim)} 0%, ${css(lite)} 14%, ${css(rgbc)} 48%, ${css(deep)} 100%)`,
  };
};

// Parse token modifiers: e.g. 'red_outline', 'white_outline', 'hollow', 'red_outline:italic', 'yellow:italic', 'green:rainbow:italic'
export const parseToken = (raw: string, st: XSStyle = XS_DEFAULT) => {
  const parts = raw.split(':');
  let baseName = parts[0] || 'white';
  let outline = parts.includes('outline');
  let hollow = parts.includes('hollow');
  const italic = parts.includes('italic');
  const rainbow = parts.includes('rainbow');
  if (baseName === 'hollow' || baseName === 'white_outline') {
    outline = true;
    hollow = true;
    baseName = 'hollow';
  } else if (baseName === 'outline') {
    outline = true;
    baseName = 'outline';
  } else if (baseName.endsWith('_outline')) {
    outline = true;
    baseName = baseName.slice(0, -'_outline'.length) || 'outline';
  }
  const col = st.colors[baseName] ?? (baseName.startsWith('#') ? baseName : '#ffffff');
  return {col, outline, hollow, italic, rainbow};
};

const isWhite = (col: string) => col.toLowerCase() === '#ffffff';

const base = (st: XSStyle, col: string, italic: boolean): React.CSSProperties => ({
  fontFamily: st.family, fontWeight: st.weight, fontSize: '1em', letterSpacing: `${st.tracking}em`, lineHeight: 1.12,
  fontStyle: italic ? 'italic' : 'normal', whiteSpace: 'pre', color: col,
});

// Back layer: AE two-tier black drop shadow (tight down-right + wide ambient halo) + Deep Glow 3 own-colour bloom
export const backStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false, glowOverride?: string): React.CSSProperties => {
  const tok = parseToken(c, st);
  const col = tok.col; const rgbc = rgb(col); const white = isWhite(col);
  const italic = forceItalic || tok.italic;
  const outline = forceOutline || tok.outline;
  const hollow = tok.hollow;
  const glowRgb = glowOverride ? rgb(parseToken(glowOverride, st).col) : (white || hollow) ? [255, 255, 255] : rgbc;
  const glowBoost = glowOverride || col.toLowerCase() === st.colors.red.toLowerCase() || (outline && !hollow) ? 1.25 : 1.0;
  const g1 = !glowOverride && (white || hollow) ? 0.50 : st.glowAlpha;
  const g2 = !glowOverride && (white || hollow) ? 0.25 : st.glow2Alpha;
  const g3 = !glowOverride && (white || hollow) ? 0.12 : 0.36;

  const shadows = [
    `${st.dx}px ${st.dy}px ${st.blur}px rgba(0,0,0,${st.shadowAlpha})`,
    `0px 0px ${st.ambientBlur}px rgba(0,0,0,${st.ambientAlpha})`,
    `0px 2px ${Math.round(st.ambientBlur * 1.7)}px rgba(0,0,0,${(st.ambientAlpha * 0.65).toFixed(2)})`,
    `0 0 ${Math.round(st.glow * glowBoost)}px ${css(glowRgb, g1)}`,
    `0 0 ${Math.round(st.glow2 * glowBoost)}px ${css(glowRgb, g2)}`,
    `0 0 ${Math.round(st.glow2 * 1.9 * glowBoost)}px ${css(glowRgb, g3)}`,
  ];

  // For white-stroked emphasis words, give the back layer a matching outer stroke width so shadow/glow hugs the full outer silhouette
  const stroke = outline
    ? `${hollow ? st.strokeWidth : st.strokeWidth * 2}px ${hollow ? 'rgba(255,255,255,0.88)' : css(glowRgb, 0.92)}`
    : (st.edge > 0 ? `${st.edge * 2}px rgba(0,0,0,0.85)` : undefined);
  return {
    ...base(st, col, italic),
    color: hollow ? 'rgba(0,0,0,0.35)' : (outline ? col : (white ? '#ffffff' : col)),
    WebkitTextStroke: stroke,
    paintOrder: 'stroke fill',
    textShadow: shadows.join(', '),
    filter: (white || hollow)
      ? `drop-shadow(0 0 12px rgba(255,255,255,0.38))`
      : `drop-shadow(0 0 ${Math.round(18 * glowBoost)}px ${css(glowRgb, 0.58)})`,
  };
};

// Fill layer: AE S_Gradient vertical top-to-bottom + Bevel Alpha 2 crisp top specular rim,
// OR rich vivid red/accent fill for white-stroked emphasis words, OR translucent dark fill for hollow white-stroke words
export const fillStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false): React.CSSProperties => {
  const tok = parseToken(c, st);
  const col = tok.col; const rgbc = rgb(col); const white = isWhite(col);
  const italic = forceItalic || tok.italic;
  const outline = forceOutline || tok.outline;
  if (tok.hollow) {
    return {
      ...base(st, 'rgba(0,0,0,0.34)', italic),
      color: 'rgba(0,0,0,0.34)',
    };
  }
  if (outline) {
    // Rich vivid red/accent interior (matches deagzzzshorts "NO WAY" / "WOULD'VE CAME" / "IS THAT SUPPOSED")
    const topC = mix(rgbc, [255, 215, 215], 0.16);
    const botC = mix(rgbc, [0, 0, 0], 0.14);
    return {
      ...base(st, col, italic),
      color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text',
      backgroundImage: `linear-gradient(180deg, ${css(topC)} 0%, ${css(rgbc)} 45%, ${css(botC)} 100%)`,
    };
  }
  const rim = white ? [255, 255, 255] : mix(rgbc, [255, 255, 255], Math.min(0.72, st.bevel ?? 0.34));
  const lite = white ? [255, 255, 255] : mix(rgbc, [255, 255, 255], st.letterLight);
  const deep = white ? [234, 236, 242] : mix(rgbc, [0, 0, 0], 0.10);
  return {
    ...base(st, col, italic),
    color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text',
    backgroundImage: `linear-gradient(${st.letterAngle}deg, ${css(rim)} 0%, ${css(lite)} 10%, ${css(rgbc)} 46%, ${css(deep)} 100%)`,
  };
};

// Outer-only white border behind solid fill for red_outline (so thin stems like 1/I/L keep 100% vivid red interior!)
const strokeUnderStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false): React.CSSProperties => {
  const tok = parseToken(c, st);
  const italic = forceItalic || tok.italic;
  const outline = (forceOutline || tok.outline) && !tok.hollow;
  if (!outline) {
    return {...base(st, 'transparent', italic), color: 'transparent'};
  }
  return {
    ...base(st, '#ffffff', italic),
    color: '#ffffff',
    WebkitTextStroke: `${(st.strokeWidth * 2.0).toFixed(1)}px #ffffff`,
    WebkitTextFillColor: '#ffffff',
    paintOrder: 'stroke fill',
    filter: 'drop-shadow(0 0 3px rgba(255,255,255,0.72))',
  };
};

// Crisp white stroke-over-fill layer for hollow white_outline words (short7 "PROFESSIONALS")
const strokeOverStyle = (c: string, st: XSStyle = XS_DEFAULT, forceItalic = false, forceOutline = false): React.CSSProperties => {
  const tok = parseToken(c, st);
  const italic = forceItalic || tok.italic;
  const isHollow = tok.hollow && (forceOutline || tok.outline);
  if (!isHollow) {
    return {...base(st, 'transparent', italic), color: 'transparent'};
  }
  return {
    ...base(st, 'transparent', italic),
    color: 'transparent',
    WebkitTextStroke: `${st.strokeWidth}px #ffffff`,
    filter: 'drop-shadow(0 0 4px rgba(255,255,255,0.78))',
  };
};

// Moving white shine strictly INSIDE colored letters (Pass 3 calibrated against 60fps short1/short5/short7):
// Fast slanted soft-feathered Gaussian-like white light bands gliding across the glyphs (angle ~106deg matching italic slant)
export const shineMask = (t: number, st: XSStyle = XS_DEFAULT, seed = 0, secondary = false): React.CSSProperties => {
  const ang = (st.shineAngle ?? 106) + (secondary ? -5 : 0);
  const period = secondary ? Math.round(st.shinePeriod * 1.43) : st.shinePeriod;
  const speed = secondary ? -st.shineSpeed * 0.45 : st.shineSpeed;
  const alpha = secondary ? st.shine * 0.52 : st.shine;
  const w = Math.min(46, st.shineWidth * 54 * (secondary ? 1.18 : 1.0));
  const m = `linear-gradient(${ang}deg, transparent ${50 - w}%, rgba(0,0,0,${(alpha * 0.28).toFixed(3)}) ${50 - w * 0.56}%, rgba(0,0,0,${alpha.toFixed(3)}) 50%, rgba(0,0,0,${(alpha * 0.28).toFixed(3)}) ${50 + w * 0.56}%, transparent ${50 + w}%)`;
  const x = ((t * speed + seed * (secondary ? 89 : 137)) % period + period) % period;
  const sz = `${period}px 100%`;
  return {
    WebkitMaskImage: m, maskImage: m, WebkitMaskSize: sz, maskSize: sz, WebkitMaskRepeat: 'repeat-x', maskRepeat: 'repeat-x',
    WebkitMaskPosition: `${x.toFixed(1)}px 0`, maskPosition: `${x.toFixed(1)}px 0`,
  };
};

export type Glyph = {t: string; c: string; o: number; b?: number; italic?: boolean; outline?: boolean};

const wordSpan = (g: Glyph, i: number, styleFn: (c: string, it: boolean, out: boolean) => React.CSSProperties, lineItalic: boolean, t = 0) => {
  const blurFilter = g.b && g.b > 0.1 ? `blur(${g.b.toFixed(1)}px)` : undefined;
  const tok = parseToken(g.c);
  const rainbowFilter = tok.rainbow ? `hue-rotate(${((t * 260 + i * 35) % 360).toFixed(1)}deg)` : undefined;
  const s = styleFn(g.c, lineItalic || Boolean(g.italic), Boolean(g.outline));
  const combinedFilter = [s.filter, rainbowFilter, blurFilter].filter(Boolean).join(' ') || undefined;
  return (
    <span key={i} style={{...s, opacity: g.o, filter: combinedFilter, display: 'inline-block'}}>
      {g.t}
    </span>
  );
};

// Measured raw line width in px at st.size
export const measureLineWidth = (words: string[], st: XSStyle = XS_DEFAULT, g: number = st.gap) =>
  words.reduce((a, t) => a + measureText({text: t, fontFamily: st.family, fontWeight: String(st.weight), fontSize: st.size, letterSpacing: `${st.tracking}em`}).width, 0)
  + Math.max(0, words.length - 1) * g * st.size + st.strokeWidth * 2 + st.dx + 12;

// Fit: scale a line down if it would come within 64 px of frame edges (with room for subtle float/scale)
export const lineFit = (words: string[], st: XSStyle = XS_DEFAULT, g: number = st.gap, safety = 1.07) => {
  const wid = measureLineWidth(words, st, g);
  return Math.min(1, (1080 - 128) / safety / Math.max(1, wid));
};

export const XSLine: React.FC<{
  gs: Glyph[]; t: number; st?: XSStyle; gap?: number; seed?: number;
  fitOverride?: number; italic?: boolean; hueDeg?: number;
  preset?: TextPresetId; dur?: number; glowColor?: string;
}> = ({gs, t, st = XS_DEFAULT, gap, seed = 0, fitOverride, italic = false, hueDeg = 0, preset, dur = 2.015, glowColor}) => {
  const sp = preset ? POORI_TEXT_PRESETS[preset] : undefined;
  const effSt = sp ? resolvePooriStyle(preset!, st, t, dur) : st;
  const effItalic = sp ? (italic || sp.italic) : italic;
  const g = gap ?? effSt.gap;
  const fit = fitOverride ?? lineFit(gs.map((x) => x.t), effSt, g);
  const row: React.CSSProperties = {
    display: 'flex', justifyContent: 'center', alignItems: 'baseline',
    gap: `${g}em`, fontSize: effSt.size * fit,
  };
  const over: React.CSSProperties = {...row, position: 'absolute', left: 0, top: 0, width: '100%'};

  const hasSolidOutline = Boolean(sp?.strokePx) || gs.some((x) => {
    const tok = parseToken(x.c, effSt);
    return (x.outline || tok.outline) && !tok.hollow;
  });
  const hasHollowOutline = gs.some((x) => {
    const tok = parseToken(x.c, effSt);
    return (x.outline || tok.outline) && tok.hollow;
  });
  const isMultiColorCaptionPreset = sp && (sp.id === 'poori_text' || sp.id === 'vipfx_text');
  const hasColored = Boolean(sp && !isMultiColorCaptionPreset) || gs.some((x) => {
    const tok = parseToken(x.c, effSt);
    return !isWhite(tok.col) && !tok.hollow;
  });
  const shade = effSt.shade > 0 ? `linear-gradient(180deg, transparent 50%, rgba(0,0,0,${effSt.shade}) 100%)` : undefined;

  // White shine applies strictly inside solid colored letters (never over pure white or hollow stroked words)
  const shineW = (c: string, it: boolean, out: boolean): React.CSSProperties => {
    const tok = parseToken(c, effSt);
    const forceColored = Boolean(sp && !isMultiColorCaptionPreset);
    const skip = (!forceColored && isWhite(tok.col)) || tok.hollow || (out && !tok.col);
    return {
      ...base(effSt, '#ffffff', it),
      color: skip ? 'rgba(255,255,255,0)' : '#ffffff',
    };
  };

  // Layer 39 randomdisplace (mag: 50->0, evo: 22.41->0, ease=EASE_DISPLACE) + motionblur4 (tune: 1.9->0)
  const dispP = sp?.displace ? Math.min(1, t / Math.max(0.2, dur * 0.4923)) : 1;
  const dispMag = sp?.displace ? 50 * (1 - EASE_DISPLACE(dispP)) : 0;
  const dispEvo = sp?.displace ? 22.41 * (1 - EASE_DISPLACE(dispP)) : 0;
  const dispBlur = sp?.displace ? 1.9 * Math.max(0, 1 - t / Math.max(0.2, dur * 0.5166)) * 3.8 : 0;

  const renderSpan = (
    x: Glyph,
    i: number,
    styleFn: (c: string, it: boolean, out: boolean) => React.CSSProperties,
  ) => {
    const dx = dispMag > 0.2 ? dispMag * 0.42 * Math.sin(dispEvo * 1.9 + i * 2.3 + seed) : 0;
    const dy = dispMag > 0.2 ? dispMag * 0.42 * Math.cos(dispEvo * 1.7 + i * 3.1 + seed) : 0;
    const extraBlur = (x.b ?? 0) + dispBlur;
    const blurFilter = extraBlur > 0.15 ? `blur(${extraBlur.toFixed(1)}px)` : undefined;
    const tok = parseToken(x.c, effSt);
    const rainbowFilter = tok.rainbow && !sp?.rainbow14 ? `hue-rotate(${((t * 260 + i * 35) % 360).toFixed(1)}deg)` : undefined;
    const wf = wordFontOf(x.c);
    const s0 = styleFn(x.c, effItalic || Boolean(x.italic) || Boolean(wf?.italic), Boolean(x.outline) || Boolean(sp?.strokePx));
    const s = wf ? {...s0, fontFamily: wf.family, fontWeight: wf.weight, letterSpacing: `${wf.tracking ?? 0.04}em`} : s0;
    const combinedFilter = [s.filter, rainbowFilter, blurFilter].filter(Boolean).join(' ') || undefined;
    return (
      <span
        key={i}
        style={{
          ...s,
          opacity: x.o,
          filter: combinedFilter,
          display: 'inline-block',
          transform: (Math.abs(dx) > 0.1 || Math.abs(dy) > 0.1) ? `translate(${dx.toFixed(1)}px, ${dy.toFixed(1)}px)` : undefined,
        }}>
        {x.t}
      </span>
    );
  };

  // Layer 40 wavewarp2 + fractalwarp4 SVG displacement filter
  const waveId = sp?.waveWarp ? `pw-${seed}-${Math.round(t * 60)}` : undefined;
  const waveFreqY = 0.018 + 0.004 * Math.sin(t * 3.1);
  const waveScale = sp?.waveWarp ? 7.5 : 0;

  const backFn = sp
    ? (c: string, it: boolean, out: boolean) => pooriBackStyle(c, sp, effSt, t, it, out, glowColor)
    : (c: string, it: boolean, out: boolean) => backStyle(c, effSt, it, out, glowColor);
  const fillFn = sp
    ? (c: string, it: boolean, out: boolean) => pooriFillStyle(c, sp, effSt, t, it, out)
    : (c: string, it: boolean, out: boolean) => fillStyle(c, effSt, it, out);

  const outerFilters = [
    Math.abs(hueDeg) > 0.5 ? `hue-rotate(${hueDeg.toFixed(1)}deg)` : '',
    waveId ? `url(#${waveId})` : '',
  ].filter(Boolean).join(' ') || undefined;

  // se_text5 wipe2 feathered left-to-right reveal (end: 0.004 -> 1.000 over first 55% of dur, feather=9.1%)
  const wipePct = sp?.wipeReveal ? Math.min(115, (t / Math.max(0.28, dur * 0.55)) * 115) : 115;
  const wipeMask = sp?.wipeReveal && wipePct < 112
    ? `linear-gradient(90deg, #000 0%, #000 ${Math.max(0, wipePct - 9.1).toFixed(1)}%, transparent ${Math.min(100, wipePct).toFixed(1)}%, transparent 100%)`
    : undefined;

  const usePooriStripes = Boolean(sp?.stripes);
  const useDefaultShine = !sp && effSt.shine > 0 && hasColored;

  return (
    <div
      style={{
        position: 'relative',
        filter: outerFilters,
        transform: sp?.skewDeg ? `skewX(${sp.skewDeg}deg)` : undefined,
        WebkitMaskImage: wipeMask,
        maskImage: wipeMask,
      }}>
      {waveId && (
        <svg width={0} height={0} style={{position: 'absolute', pointerEvents: 'none'}}>
          <defs>
            <filter id={waveId} x="-10%" y="-20%" width="120%" height="140%">
              <feTurbulence type="fractalNoise" baseFrequency={`0.008 ${waveFreqY.toFixed(4)}`} numOctaves={2} seed={Math.round(t * 14) % 97} result="turb" />
              <feDisplacementMap in="SourceGraphic" in2="turb" scale={waveScale} xChannelSelector="R" yChannelSelector="G" />
            </filter>
          </defs>
        </svg>
      )}
      <div style={row}>{gs.map((x, i) => renderSpan(x, i, backFn))}</div>
      {hasSolidOutline && (
        <div style={over}>
          {gs.map((x, i) => renderSpan(x, i, (c, it, out) => strokeUnderStyle(c, effSt, it, out)))}
        </div>
      )}
      <div style={over}>{gs.map((x, i) => renderSpan(x, i, fillFn))}</div>
      {usePooriStripes && hasColored && (
        <div style={{...over, ...pooriStripesMask(t, dur, seed)}}>
          {gs.map((x, i) => renderSpan(x, i, (c, it, out) => shineW(c, it, out)))}
        </div>
      )}
      {useDefaultShine && (
        <>
          <div style={{...over, ...shineMask(t, effSt, seed, false)}}>
            {gs.map((x, i) => wordSpan(x, i, (c, it, out) => shineW(c, it, out), effItalic, t))}
          </div>
          <div style={{...over, ...shineMask(t, effSt, seed, true)}}>
            {gs.map((x, i) => wordSpan(x, i, (c, it, out) => shineW(c, it, out), effItalic, t))}
          </div>
        </>
      )}
      {hasHollowOutline && (
        <div style={over}>
          {gs.map((x, i) => renderSpan(x, i, (c, it, out) => strokeOverStyle(c, effSt, it, out)))}
        </div>
      )}
      {shade && (
        <div style={{...over, WebkitMaskImage: shade, maskImage: shade}}>
          {gs.map((x, i) => renderSpan(x, i, (_c, it) => base(effSt, '#000', it)))}
        </div>
      )}
    </div>
  );
};

// All verified deagzzzshorts fonts:
//   1. LEMON MILK (MARSNEV, free personal / commercial license) - primary captions, speech, outlined emphasis
//   2. Rubik (Google Fonts, SIL OFL 1.1) - short1 titles/actions, short3/short7 outros, @DEAGZZZSHORTS watermark
//   3. Luckiest Guy (Google Fonts, Apache 2.0) - short4 *FLASHBACK* callout badge
//   4. Montserrat (Google Fonts, SIL OFL 1.1) - legacy fallback
export const xsFontFaces = [
  ['LemonMilkBold', 'fonts/lemonmilk/LEMONMILK-Bold.otf', '100 900', 'normal'], ['LemonMilkBold', 'fonts/lemonmilk/LEMONMILK-BoldItalic.otf', '100 900', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Bold.otf', '700', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-BoldItalic.otf', '700', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Medium.otf', '500', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-MediumItalic.otf', '500', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Regular.otf', '400', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-RegularItalic.otf', '400', 'italic'],
  ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-Light.otf', '300', 'normal'], ['LemonMilk', 'fonts/lemonmilk/LEMONMILK-LightItalic.otf', '300', 'italic'],
  ['Rubik', 'fonts/rubik/Rubik-Normal.ttf', '100 900', 'normal'], ['Rubik', 'fonts/rubik/Rubik-Italic.ttf', '100 900', 'italic'],
  ['LuckiestGuy', 'fonts/luckiestguy/LuckiestGuy-Regular.ttf', '400', 'normal'],
  ['Fredoka', 'fonts/fredoka-700-normal.woff2', '700', 'normal'],
  ['Montserrat', 'fonts/montserrat-var-normal.woff2', '100 900', 'normal'], ['Montserrat', 'fonts/montserrat-var-italic.woff2', '100 900', 'italic'],
  ['Poppins', 'fonts/Poppins-ExtraBoldItalic.ttf', '800', 'italic'], ['Poppins', 'fonts/Poppins-BlackItalic.ttf', '900', 'italic'],
  ['Baloo2', 'fonts/Baloo2.ttf', '400 800', 'normal'],
] as const;

// deagzzz per-word font switch (refs mix 3-5 faces inside one caption): colour token part, e.g. 'green:italic:poppins'
export const WORD_FONTS: Record<string, {family: string; weight: number; italic?: boolean; tracking?: number}> = {
  poppins: {family: 'Poppins', weight: 800, italic: true, tracking: 0.02},
  poppinsblack: {family: 'Poppins', weight: 900, italic: true, tracking: 0.01},
  mont: {family: 'Montserrat', weight: 800, tracking: 0.04},
  montblack: {family: 'Montserrat', weight: 900, tracking: 0.03},
  lemon: {family: 'LemonMilkBold', weight: 700, tracking: 0.06},
  baloo: {family: 'Baloo2', weight: 800, tracking: 0.03},
  fredoka: {family: 'Fredoka', weight: 700, tracking: 0.04},
  luckiest: {family: 'LuckiestGuy', weight: 400, tracking: 0.05},
};
export const wordFontOf = (c: string) => {
  const k = c.split(':').find((x) => x in WORD_FONTS);
  return k ? WORD_FONTS[k] : undefined;
};
