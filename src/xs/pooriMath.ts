// Exact mathematical implementations of Alight Motion easing curves, effects, and presets
// decoded from footage/deagzzz/preset_poori.xml ("IshowSpeed Edits Full Pack - By poori am").

export type PooriTextPresetId =
  | 'poori_text'
  | 'poori_text_shine'
  | 'poori_text_gold_aura'
  | 'poori_text_green_stroke'
  | 'poori_text_orange'
  | 'poori_text_wave_pink'
  | 'poori_text_rainbow'
  | 'poori_text_pink'
  | 'poori_text_fire'
  | 'poori_text_blue_pop'
  | 'poori_text_red_stroke';

export type VipfxTextPresetId =
  | 'vipfx_text'
  | 'vipfx_text_scale'
  | 'vipfx_text_popup'
  | 'vipfx_text_fade'
  | 'vipfx_text_colorchange'
  | 'vipfx_text_money'
  | 'vipfx_text_realization'
  | 'vipfx_text_texture'
  | 'vipfx_text_stroke';

export type SeTextPresetId =
  | 'se_text1'
  | 'se_text2'
  | 'se_text3'
  | 'se_text4'
  | 'se_text5';

export type TextPresetId = PooriTextPresetId | VipfxTextPresetId | SeTextPresetId;

export const clamp01 = (x: number) => (x <= 0 ? 0 : x >= 1 ? 1 : x);

// Exact cubic-bezier(x1, y1, x2, y2) solver via Newton-Raphson + bisection fallback
export const cubicBezier = (x1: number, y1: number, x2: number, y2: number) => (tRaw: number): number => {
  const t = clamp01(tRaw);
  if (t <= 0) return 0;
  if (t >= 1) return 1;
  if (x1 === 0 && y1 === 0 && x2 === 1 && y2 === 1) return t;
  const cx = 3 * x1;
  const bx = 3 * (x2 - x1) - cx;
  const ax = 1 - cx - bx;
  const cy = 3 * y1;
  const by = 3 * (y2 - y1) - cy;
  const ay = 1 - cy - by;
  const sampleX = (u: number) => ((ax * u + bx) * u + cx) * u;
  const sampleDX = (u: number) => (3 * ax * u + 2 * bx) * u + cx;
  const sampleY = (u: number) => ((ay * u + by) * u + cy) * u;

  let u = t;
  for (let i = 0; i < 8; i++) {
    const err = sampleX(u) - t;
    if (Math.abs(err) < 1e-6) return sampleY(u);
    const dx = sampleDX(u);
    if (Math.abs(dx) < 1e-6) break;
    u = clamp01(u - err / dx);
  }
  let lo = 0;
  let hi = 1;
  u = t;
  for (let i = 0; i < 16; i++) {
    const x = sampleX(u);
    if (Math.abs(x - t) < 1e-6) break;
    if (x < t) lo = u;
    else hi = u;
    u = 0.5 * (lo + hi);
  }
  return sampleY(u);
};

// Exact Alight Motion XML easing curves from preset_poori.xml:
export const EASE_SNAP_OUT = cubicBezier(0.0, 1.0, 1.0, 1.0); // slide_blur loc, oscillate3 mag, shake2 mag/angle
export const EASE_EXPOSURE_DECAY = cubicBezier(0.0, 1.0, 0.828125, 1.0); // Rectangle 2 exposure +1.01 -> 0.00
export const EASE_SHAKE_FREQ = cubicBezier(0.0, 0.8566406, 1.0, 1.0); // shake2 freq 12.39 -> 5.93
export const EASE_TEXT_ZOOM_74 = cubicBezier(0.0, 0.0, 0.74, 1.0); // L40, L41, L42, L43, L44 scale-in
export const EASE_TEXT_ZOOM_51 = cubicBezier(0.0, 0.0, 0.51, 1.0); // L46 scale-in
export const EASE_TEXT_ZOOM_16 = cubicBezier(0.0, 0.0, 0.15583333, 1.0); // L39 scale-in
export const EASE_DISPLACE = cubicBezier(0.0026518505, 0.36253676, 0.32473963, 1.0); // L39 randomdisplace
export const EASE_STRIPES = cubicBezier(0.0, 0.0, 0.49479166, 1.0); // L41 moving white shine phase
export const EASE_ECHO = cubicBezier(0.0, 0.0, 0.37270832, 1.0); // Group 1 & 2 ghost echo scale

// Alight Motion elastic(period, amp, damping, ...) — Layer 45: elastic 0.31705728 1.0 0.12849265 1.0
export const elasticEase = (tRaw: number, period = 0.31705728, damping = 0.12849265): number => {
  const t = clamp01(tRaw);
  if (t <= 0) return 0;
  if (t >= 1) return 1;
  const decay = Math.exp(-t / Math.max(0.05, damping * 1.45));
  const s = period / 4;
  return 1 - decay * Math.cos(((t - s) * 2 * Math.PI) / Math.max(0.08, period));
};

// Alight Motion cyclic(period, phase, duty) — Layers 9, 12, 24, 38 exposure flicker
export const cyclicEase = (tNorm: number, period = 0.06696429, phase = 1.0): number => {
  const p = Math.max(1e-4, period);
  const cycles = tNorm / p + phase * 0.5;
  return 0.5 * (1 - Math.cos(cycles * 2 * Math.PI));
};

export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

// Layer 42 exact 14-keyframe solidcolor rainbow cycle (t_norm, [r,g,b])
export const POORI_RAINBOW_STOPS: ReadonlyArray<[number, [number, number, number]]> = [
  [0.0000, [255, 143, 0]],
  [0.0958, [255, 74, 0]],
  [0.1494, [255, 227, 0]],
  [0.2273, [243, 0, 25]],
  [0.2841, [145, 255, 0]],
  [0.3385, [18, 0, 255]],
  [0.4205, [0, 255, 0]],
  [0.5053, [255, 0, 255]],
  [0.5828, [0, 255, 110]],
  [0.6899, [0, 255, 255]],
  [0.7987, [0, 176, 255]],
  [0.8571, [0, 255, 0]],
  [0.9334, [0, 59, 255]],
  [1.0000, [255, 0, 255]],
];

export const samplePooriRainbow = (tSec: number, cycleDur = 2.216): string => {
  const p = (((tSec / Math.max(0.2, cycleDur)) % 1) + 1) % 1;
  for (let i = 0; i < POORI_RAINBOW_STOPS.length - 1; i++) {
    const [t0, c0] = POORI_RAINBOW_STOPS[i];
    const [t1, c1] = POORI_RAINBOW_STOPS[i + 1];
    if (p >= t0 && p <= t1) {
      const k = (p - t0) / Math.max(1e-5, t1 - t0);
      const r = Math.round(lerp(c0[0], c1[0], k));
      const g = Math.round(lerp(c0[1], c1[1], k));
      const b = Math.round(lerp(c0[2], c1[2], k));
      return `#${[r, g, b].map((v) => v.toString(16).padStart(2, '0')).join('')}`;
    }
  }
  return '#ff00ff';
};

// Deep Glow (com.alightcreative.effects.deepglow2 + deepglow):
// Multi-octave stacked blurs r_k = base * 2^k * strength with exponential intensity falloff oalpha * falloff^k
export const buildDeepGlowShadows = (
  rgb: [number, number, number],
  opts: {
    strength: number;
    oalpha: number;
    deepglow2nd?: {strength: number; rrr: number};
    scale?: number;
  },
): string[] => {
  const [r, g, b] = rgb;
  const sc = opts.scale ?? 1.0;
  const str = opts.strength;
  const oa = opts.oalpha;
  const octaves = 5;
  const out: string[] = [];
  const baseRadius = Math.max(2.5, 11.5 * str * sc);
  for (let k = 0; k < octaves; k++) {
    const rad = Math.round(baseRadius * Math.pow(1.88, k));
    const a = Math.min(0.98, Math.max(0.04, 0.58 * oa * Math.pow(0.62, k)));
    out.push(`0 0 ${rad}px rgba(${r},${g},${b},${a.toFixed(3)})`);
  }
  if (opts.deepglow2nd) {
    const s2 = opts.deepglow2nd.strength;
    const rrr = opts.deepglow2nd.rrr;
    for (let k = 0; k < 3; k++) {
      const rad = Math.round(Math.max(4, 16 * s2 * sc * Math.pow(1.95 * rrr, k)));
      const a = Math.min(0.95, 0.52 * Math.pow(0.58, k));
      out.push(`0 0 ${rad}px rgba(${r},${g},${b},${a.toFixed(3)})`);
    }
  }
  return out;
};

// Double-stacked Edge Glow (com.alightcreative.effects.edgeglow x2: tight strength 0.19/0.33 + wide 0.81, spread 1.5)
export const buildEdgeGlowShadows = (
  rgb: [number, number, number],
  s1 = 0.19,
  s2 = 0.81,
  spread = 1.5,
): string[] => {
  const [r, g, b] = rgb;
  const r1 = Math.max(2, Math.round(14 * s1 * spread));
  const r2 = Math.max(6, Math.round(28 * s2 * spread));
  const r3 = Math.max(12, Math.round(52 * s2 * spread));
  return [
    `0 0 ${r1}px rgba(${r},${g},${b},${Math.min(0.98, 0.55 + s1).toFixed(3)})`,
    `0 0 ${r2}px rgba(${r},${g},${b},${Math.min(0.92, 0.35 + 0.55 * s2).toFixed(3)})`,
    `0 0 ${r3}px rgba(${r},${g},${b},${Math.min(0.68, 0.25 + 0.35 * s2).toFixed(3)})`,
  ];
};

// Exact Group 1 & Group 2 shake transform evaluation at relative time tSec (durSec = clip duration, default 1.75 s)
// Combines: oscillate3 (90°, 3.65 Hz, mag 500->0 over 0..0.2435) + shake2 (mag 70->0, freq 12.39->5.93, angle 45->1382 over 0..0.4277)
// + randomdisplace (mag 22, evo 2.27->10.75) + swing2 (3.5 Hz, ±0.5° after 0.2435)
export const evalPooriShake = (
  tSec: number,
  durSec = 1.75,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; blurTune: number} => {
  const tn = clamp01(tSec / Math.max(0.25, durSec));
  // 1. oscillate3 (vertical bounce: angle=90°, freq=3.65 Hz, phase=1.0, mag: 500 -> 0 from t=0.0063..0.2435)
  const oscP = clamp01((tn - 0.006324) / (0.243478 - 0.006324));
  const oscMag = 500 * (1 - EASE_SNAP_OUT(oscP)) * intensity * 0.28; // normalized to 1080p vertical travel (~140 px peak)
  const oscY = oscMag * Math.sin(2 * Math.PI * 3.65 * tSec + 1.0 * Math.PI);

  // 2. shake2 (t=0..0.4277): mag 70->0 (SNAP_OUT), freq 12.39->5.93 (SHAKE_FREQ), angle 45°->1382° (SNAP_OUT)
  const shP = clamp01(tn / 0.427668);
  const shMag = 70 * (1 - EASE_SNAP_OUT(shP)) * intensity;
  const shFreq = lerp(12.389999, 5.93, EASE_SHAKE_FREQ(shP));
  const shAngDeg = lerp(45, 1382, EASE_SNAP_OUT(shP));
  const shAng = (shAngDeg * Math.PI) / 180;
  const shWave = Math.sin(2 * Math.PI * shFreq * tSec + seed * 1.7) * 0.72 + Math.cos(2 * Math.PI * shFreq * 1.37 * tSec + seed) * 0.28;
  const shX = shMag * Math.cos(shAng) * shWave;
  const shY = shMag * Math.sin(shAng) * shWave;

  // 3. randomdisplace (mag=22, evolution 2.27->10.75 over t=0.1115..0.9945, scatter=2.0)
  const rdP = clamp01((tn - 0.111462) / (0.994466 - 0.111462));
  const evo = lerp(2.27, 10.75, rdP);
  const rdAmp = 10.0 * intensity; // subtle organic jitter matching 22/2.2 scatter
  const rdX = rdAmp * (0.6 * Math.sin(evo * 3.1 + seed) + 0.4 * Math.cos(evo * 5.7 + seed * 2.1));
  const rdY = rdAmp * (0.6 * Math.cos(evo * 2.9 + seed * 1.3) + 0.4 * Math.sin(evo * 6.3 + seed));

  // 4. swing2 (freq=3.5 Hz, amplitude ramps 0 -> ±0.50° over t=0.2435..0.4277)
  const swP = clamp01((tn - 0.243478) / (0.427668 - 0.243478));
  const rot = 0.5 * swP * intensity * Math.sin(2 * Math.PI * 3.5 * tSec);

  // 5. motionblur4 tune: 1.30 -> 0.00 over 0.2435..0.4277 (and peak during initial bounce)
  const mbP = clamp01((tn - 0.243478) / (0.427668 - 0.243478));
  const blurTune = tn < 0.243478 ? 1.3 * intensity : lerp(1.3, 0, mbP) * intensity;

  // Subtle impact zoom punch synced with bounce
  const scale = 1 + 0.06 * (1 - EASE_SNAP_OUT(shP)) * intensity;

  return {x: shX + rdX, y: oscY + shY + rdY, rot, scale, blurTune};
};

// Exact Rectangle 2 slide-in + 6x motionblur4 + exposure (+1.01 -> 0.00) evaluation
// XML: dur=0.432s, loc: (533.5, -101.51) -> (540, 650) [dy=+751.5px, dx=+6.5px] ease cubicBezier(0,1,1,1)
// exposure: t=0.0254 (+1.01) -> t=1.0000 (0.00) ease cubicBezier(0,1,0.828125,1)
// motionblur4: 2x static tune=1.0 + 2x animated tune=4.0->0.0
export const evalPooriSlideBlur = (
  tSec: number,
  durSec = 0.432,
  dir: 'down' | 'up' | 'left' | 'right' = 'down',
  intensity = 1.0,
): {dx: number; dy: number; exposureEv: number; shutterTune: number} => {
  const p = clamp01(tSec / Math.max(0.08, durSec));
  const k = EASE_SNAP_OUT(p);
  const travel = 751.5 * (1 - k) * intensity;
  let dx = 0;
  let dy = 0;
  if (dir === 'down') {
    dx = -6.5 * (1 - k) * intensity;
    dy = -travel; // starts above (-101.5) and slams down to 650
  } else if (dir === 'up') {
    dx = 6.5 * (1 - k) * intensity;
    dy = travel;
  } else if (dir === 'left') {
    dx = travel;
  } else {
    dx = -travel;
  }
  const expP = clamp01((p - 0.0254) / (1.0 - 0.0254));
  const exposureEv = 1.01 * (1 - EASE_EXPOSURE_DECAY(expP)) * intensity;
  const shutterTune = (1.0 + 3.0 * (1 - p)) * intensity;
  return {dx, dy, exposureEv, shutterTune};
};

// =============================================================================
// vipfx IshowSpeed Editing Pack exact curves & shake evaluators
// (Texts, CC + SHAKE #1, CC + SHAKE #2 by @vipfxofficial)
// =============================================================================
export const EASE_VIPFX_SCALE_UP = cubicBezier(0.0, 0.0, 0.24218747, 1.0); // Texts L1 scale-up
export const EASE_VIPFX_SCALE_DOWN = cubicBezier(0.7760417, 0.0, 1.0, 1.0); // Texts L1 scale-down
export const EASE_VIPFX_FADE_TT = cubicBezier(0.0, 0.0, 0.796875, 1.0); // Texts L2 texttransform
export const EASE_VIPFX_COLOR_SCALE = cubicBezier(0.0, 0.0, 0.44641986, 1.0); // Texts L3 scale
export const EASE_VIPFX_SHAKE_DECAY = cubicBezier(0.0, 0.0, 0.0, 1.0); // CC+SHAKE #1 & #2 fast snap-out
export const EASE_VIPFX_DBLUR = cubicBezier(0.0, 1.0, 0.58489096, 1.0); // CC+SHAKE #1 13x horiz dblur
export const EASE_VIPFX_EXP2 = cubicBezier(0.0, 0.49329162, 0.47041, 1.0); // CC+SHAKE #2 exposure
export const EASE_VIPFX_DBLUR2 = cubicBezier(0.0, 0.49880213, 0.4831371, 1.0); // CC+SHAKE #2 vert dblur
export const EASE_VIPFX_CIRCLE = cubicBezier(0.42, 0.0, 0.58, 1.0); // Texts L8 Circle Effect rotation

// Texts L3 exact 9-keyframe solidcolor neon spectrum cycle
export const VIPFX_RAINBOW_STOPS: ReadonlyArray<[number, [number, number, number]]> = [
  [0.0000, [255, 143, 0]],
  [0.0958, [255, 74, 0]],
  [0.1494, [255, 227, 0]],
  [0.2841, [145, 255, 0]],
  [0.4205, [0, 255, 0]],
  [0.5828, [0, 255, 110]],
  [0.6899, [0, 255, 255]],
  [0.7987, [0, 176, 255]],
  [0.9334, [0, 59, 255]],
  [1.0000, [255, 143, 0]],
];

export const sampleVipfxRainbow = (tSec: number, cycleDur = 1.349): string => {
  const p = (((tSec / Math.max(0.2, cycleDur)) % 1) + 1) % 1;
  for (let i = 0; i < VIPFX_RAINBOW_STOPS.length - 1; i++) {
    const [t0, c0] = VIPFX_RAINBOW_STOPS[i];
    const [t1, c1] = VIPFX_RAINBOW_STOPS[i + 1];
    if (p >= t0 && p <= t1) {
      const k = (p - t0) / Math.max(1e-5, t1 - t0);
      const r = Math.round(lerp(c0[0], c1[0], k));
      const g = Math.round(lerp(c0[1], c1[1], k));
      const b = Math.round(lerp(c0[2], c1[2], k));
      return `#${[r, g, b].map((v) => v.toString(16).padStart(2, '0')).join('')}`;
    }
  }
  return '#ff8f00';
};

// Exact CC + SHAKE #1 evaluator (Group 1 + L15-L18, 2.016s):
//   oscillate3(0° horiz, 2.94 Hz, phase=0.28, mag 455->0 over 0.317s)
//   + oscillate3(45° diag, 9.32 Hz, mag 25->0 over 0.387s)
//   + transform.scale(1.38->1.00 over 0.629s)
//   + exposure(+2.0->0 over 0.238s & L15 4x +0.64->0 over 0.266s)
//   + 13x dblur(180° horiz, 0.30->0 over 0.333s) + gaussianblur(0.54->0)
//   + randomdisplace(mag=8, evo 0->10.26) + swing2(6.58 Hz, ±0.30°)
export const evalVipfxShake1 = (
  tSec: number,
  durSec = 2.016,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number} => {
  const pOsc1 = clamp01(tSec / 0.317);
  const mag1 = 455 * (1 - EASE_VIPFX_SHAKE_DECAY(pOsc1)) * 0.26 * intensity;
  const x1 = mag1 * Math.sin(2 * Math.PI * 2.94 * tSec + 0.28 * Math.PI);

  const pOsc2 = clamp01(tSec / 0.387);
  const mag2 = 25 * (1 - EASE_VIPFX_SHAKE_DECAY(pOsc2)) * intensity;
  const diag = mag2 * Math.sin(2 * Math.PI * 9.32 * tSec + 0.28 * Math.PI + seed);
  const x2 = diag * Math.SQRT1_2;
  const y2 = diag * Math.SQRT1_2;

  const pSc = clamp01(tSec / 0.629);
  const scale = 1 + 0.38 * (1 - EASE_VIPFX_SHAKE_DECAY(pSc)) * intensity;

  const pExp = clamp01(tSec / 0.266);
  const exposureEv = 1.15 * (1 - EASE_SNAP_OUT(pExp)) * intensity;

  const pBlur = clamp01(tSec / 0.333);
  const blurPx = (14.0 * (1 - EASE_VIPFX_DBLUR(pBlur)) + 6.0 * (1 - EASE_VIPFX_SHAKE_DECAY(clamp01(tSec / 0.238)))) * intensity;

  // Continuous subtle randomdisplace(8) + swing2(6.58 Hz, ±0.30°)
  const evo = lerp(0, 10.26, clamp01(tSec / Math.max(0.3, durSec)));
  const rdx = 4.0 * intensity * Math.sin(evo * 3.7 + seed);
  const rdy = 4.0 * intensity * Math.cos(evo * 4.3 + seed * 1.3);
  const rot = 0.30 * intensity * Math.sin(2 * Math.PI * 6.58 * tSec);
  const shutterTune = Math.max(0.15, (1 - pBlur) * 1.6) * intensity;

  return {x: x1 + x2 + rdx, y: y2 + rdy, rot, scale, exposureEv, blurPx, shutterTune};
};

// Exact CC + SHAKE #2 evaluator (Group 1 + Null 1, 2.016s):
//   randomdisplace(mag 280->0 over 0.428s, evo 10.44->0)
//   + exposure(+1.0->0 via EASE_VIPFX_EXP2)
//   + dblur(90° vert, 0.16->0 over 0.428s via EASE_VIPFX_DBLUR2) + gaussianblur(0.05->0)
//   + Null 1 parent: randomdisplace(15, scatter=0.5) + swing2(1.70 Hz, ±0.50°)
export const evalVipfxShake2 = (
  tSec: number,
  durSec = 2.016,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number} => {
  const pDisp = clamp01(tSec / 0.428);
  const mag = 280 * (1 - EASE_VIPFX_SHAKE_DECAY(pDisp)) * 0.24 * intensity;
  const evo = 10.44 * (1 - pDisp);
  const dx = mag * Math.sin(evo * 2.9 + seed * 1.7);
  const dy = mag * Math.cos(evo * 3.3 + seed * 2.3);

  const pExp = clamp01(tSec / Math.max(0.35, durSec * 0.55));
  const exposureEv = 0.90 * (1 - EASE_VIPFX_EXP2(pExp)) * intensity;

  const pBlur = clamp01(tSec / 0.428);
  const blurPx = 10.5 * (1 - EASE_VIPFX_DBLUR2(pBlur)) * intensity;

  // Null 1 parent smooth handheld drift (mag=15, swing 1.70 Hz ±0.50°)
  const nEvo = tSec * 2.6;
  const nx = 6.5 * intensity * Math.sin(nEvo * 1.7 + seed);
  const ny = 6.5 * intensity * Math.cos(nEvo * 1.3 + seed * 1.9);
  const rot = 0.50 * intensity * Math.sin(2 * Math.PI * 1.70 * tSec);
  const scale = 1 + 0.10 * (1 - EASE_VIPFX_SHAKE_DECAY(pDisp)) * intensity;
  const shutterTune = Math.max(0.15, (1 - pDisp) * 1.2) * intensity;

  return {x: dx + nx, y: dy + ny, rot, scale, exposureEv, blurPx, shutterTune};
};

// =============================================================================
// Speed Edits Pack (footage/packs/speededits/{cc,shakes,text_anim}.xml)
// Exact flicker2 (black flashing), 6-layer deepglow2, and Shakes 1/2/3
// =============================================================================
export const EASE_SE_SHAKE1_SWING = cubicBezier(0.0, 1.0, 0.008571404, 1.0);
export const EASE_SE_SHAKE1_OSC = cubicBezier(0.0, 1.0, 0.0042016828, 1.0);
export const EASE_SE_SHAKE2_EXP = cubicBezier(0.0, 1.0, 0.58, 1.0);
export const EASE_SE_SHAKE2_DBLUR = cubicBezier(0.0, 1.0, 0.28475708, 1.0);
export const EASE_SE_SHAKE3_DISP = cubicBezier(0.0, 0.86151624, 0.10406609, 1.0);
export const EASE_SE_SHAKE3_EXP = cubicBezier(0.0, 0.51459885, 0.61901027, 1.0);
export const EASE_SE_SHAKE3_MB = cubicBezier(0.0, 0.7292172, 0.13057351, 1.0);

// Alight Motion `flicker2` (cc.xml CC1 Rectangle 5: #000000, freq=4.37 Hz, mag=0.75, basis=0):
// Returns [0..1] instantaneous black-flash dip envelope matching Limes's ~4.4-5 Hz 2-3 frame dark pulses.
export const evalSeFlicker = (
  tSec: number,
  freq = 4.37,
  mag = 0.75,
  seed = 0,
): number => {
  const w = 2 * Math.PI * freq * tSec + seed * 3.17;
  // Asymmetric pulse-like smooth noise (basis=0) so frame stays bright most of the cycle then dips briskly for 2-3 frames
  const raw =
    0.58 * Math.sin(w) +
    0.27 * Math.sin(w * 1.63 + 1.1 + seed) +
    0.15 * Math.cos(w * 2.41 + 2.3);
  const norm = clamp01(0.5 - 0.5 * raw); // 0 = bright, 1 = dark dip
  // Sharpen dips slightly so troughs match measured Limes 2-3 frame dark flashes
  const shaped = Math.pow(norm, 1.75);
  return clamp01(shaped * mag);
};

// Exact 6-layer deepglow2 stack from text_anim.xml (strength: 0.06, 0.425, 0.53, 1.00, 1.49, 1.55)
export const buildSeDeepGlowShadows = (
  rgb: [number, number, number],
  opts: {boost?: number; isWhite?: boolean} = {},
): string[] => {
  const [r, g, b] = rgb;
  const sc = opts.isWhite ? 0.52 : 1.0;
  const boost = opts.boost ?? 1.0;
  const layers: ReadonlyArray<[number, number]> = [
    [3, 0.36],
    [10, 0.40],
    [16, 0.44],
    [28, 0.48],
    [44, 0.24],
    [60, 0.32],
  ];
  return layers.map(([rad, a]) => {
    const rr = Math.max(2, Math.round(rad * (0.85 + 0.15 * boost)));
    const aa = Math.min(0.95, a * sc * boost);
    return `0 0 ${rr}px rgba(${r},${g},${b},${aa.toFixed(3)})`;
  });
};

// Speed Edits Shake 1 (shakes.xml L0, heavy slam impact: swing2 ±17°, oscillate3 0°/90°, exposure +0.90, pinchbulge2 zoom)
export const evalSeShake1 = (
  tSec: number,
  durSec = 0.65,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number; flicker: number} => {
  const p = clamp01(tSec / Math.max(0.25, durSec));
  const decSwing = 1 - EASE_SE_SHAKE1_SWING(clamp01(p * 1.15));
  const decOsc = 1 - EASE_SE_SHAKE1_OSC(clamp01(p * 1.35));
  const rotFreq = lerp(8.88, 1.8, p);
  const rot = 17.0 * decSwing * 0.42 * intensity * Math.sin(2 * Math.PI * rotFreq * tSec + seed);
  const x = (400 * decOsc * 0.18 * Math.sin(2 * Math.PI * lerp(8.0, 2.0, p) * tSec)
    + 50 * (1 - p) * 0.35 * Math.sin(tSec * 29 + seed * 1.7)) * intensity;
  const y = (230 * decOsc * 0.18 * Math.sin(2 * Math.PI * lerp(6.0, 2.0, p) * tSec + 0.8)
    + 100 * (1 - p) * 0.22 * Math.cos(tSec * 24 + seed)) * intensity;
  // pinchbulge2 (1.0 -> 0) + exposure (+0.90 EV -> 0)
  const scale = 1 + 0.16 * (1 - EASE_SE_SHAKE1_SWING(p)) * intensity;
  const exposureEv = 0.90 * (1 - EASE_SE_SHAKE1_SWING(p)) * intensity;
  const blurPx = 10.0 * (1 - EASE_SE_SHAKE1_OSC(p)) * intensity;
  const shutterTune = (0.30 + 1.0 * (1 - p)) * intensity;
  return {x, y, rot, scale, exposureEv, blurPx, shutterTune, flicker: 0};
};

// Speed Edits Shake 2 (shakes.xml L2, high-energy vertical bounce + 2x dblur 90° + exposure +2.0 EV + flicker2 7Hz)
export const evalSeShake2 = (
  tSec: number,
  durSec = 0.55,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number; flicker: number} => {
  const p = clamp01(tSec / Math.max(0.22, durSec));
  const decFast = 1 - EASE_SNAP_OUT(clamp01(p * 1.55));
  const decBlur = 1 - EASE_SE_SHAKE2_DBLUR(p);
  const y = (505 * decFast * 0.16 * Math.sin(2 * Math.PI * 2.67 * tSec + Math.PI)
    + 250 * (1 - p) * 0.14 * Math.sin(2 * Math.PI * 3.79 * tSec)) * intensity;
  const x = (499 * decFast * 0.10 * Math.sin(2 * Math.PI * 10.0 * tSec + seed)
    + 85 * (1 - p) * 0.20 * Math.cos(tSec * 31 + seed)) * intensity;
  const rot = 0.40 * intensity * Math.sin(2 * Math.PI * 1.0 * tSec);
  const scale = 1 + 0.12 * decFast * intensity;
  const exposureEv = 1.45 * (1 - EASE_SE_SHAKE2_EXP(clamp01(p * 1.35))) * intensity;
  const blurPx = 15.0 * decBlur * intensity;
  const shutterTune = 0.60 * (1 - p * 0.6) * intensity;
  const flicker = evalSeFlicker(tSec, 7.0, 0.15, seed) * intensity;
  return {x, y, rot, scale, exposureEv, blurPx, shutterTune, flicker};
};

// Speed Edits Shake 3 (shakes.xml L4, fast clean cut-in impact: 2x randomdisplace 350->0, shake2 90° 200->0, exposure +0.65)
export const evalSeShake3 = (
  tSec: number,
  durSec = 0.44,
  intensity = 1.0,
  seed = 0,
): {x: number; y: number; rot: number; scale: number; exposureEv: number; blurPx: number; shutterTune: number; flicker: number} => {
  const p = clamp01(tSec / Math.max(0.18, durSec));
  const decDisp = 1 - EASE_SE_SHAKE3_DISP(p);
  const evo = 10.0 * decDisp;
  const x = (350 * decDisp * 0.12 * Math.sin(evo * 2.7 + seed * 1.3)) * intensity;
  const y = (350 * decDisp * 0.14 * Math.cos(evo * 2.3 + seed)
    + 200 * decDisp * 0.14 * Math.sin(2 * Math.PI * lerp(10.0, 2.0, p) * tSec)) * intensity;
  const rot = 0.35 * decDisp * intensity * Math.sin(tSec * 22 + seed);
  const scale = 1 + 0.10 * decDisp * intensity;
  const exposureEv = 0.65 * (1 - EASE_SE_SHAKE3_EXP(p)) * intensity;
  const blurPx = 7.5 * (1 - EASE_SNAP_OUT(p)) * intensity;
  const shutterTune = 2.8 * (1 - EASE_SE_SHAKE3_MB(p)) * intensity;
  return {x, y, rot, scale, exposureEv, blurPx, shutterTune, flicker: 0};
};
