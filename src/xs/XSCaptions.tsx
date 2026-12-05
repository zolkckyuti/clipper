// Caption / action-text system copied VERBATIM from revwhoprick1-ship-it/me-editing @ claude/charming-gates-tzhexl
// (853e836385a646ed5ffcf0ec9263f8cc70b0a32a), src/xs/XSF.tsx: imports (lines 5-32), lines 59-90 + 98-118 (font loader,
// types, float/pop helpers; the FPROJECTS table 91-97 is left out) and lines 484-720 (capTop, presetEnter, Captions,
// Action). Code unchanged; only an export line was added at the end. Do not re-tune (user rule 2026-12-05).
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {XSLine, xsFontFaces, XS_DEFAULT, XSStyle, lineFit, measureLineWidth, parseToken, resolveFont, resolvePooriStyle, TextPresetId, POORI_TEXT_PRESETS} from './textStyle';
import {
  clamp01,
  cyclicEase,
  EASE_DISPLACE,
  EASE_SNAP_OUT,
  EASE_TEXT_ZOOM_16,
  EASE_TEXT_ZOOM_51,
  EASE_TEXT_ZOOM_74,
  EASE_VIPFX_CIRCLE,
  EASE_VIPFX_COLOR_SCALE,
  EASE_VIPFX_FADE_TT,
  EASE_VIPFX_SCALE_DOWN,
  EASE_VIPFX_SCALE_UP,
  elasticEase,
  evalPooriShake,
  evalPooriSlideBlur,
  evalSeFlicker,
  evalSeShake1,
  evalSeShake2,
  evalSeShake3,
  evalVipfxShake1,
  evalVipfxShake2,
  lerp,
} from './pooriMath';

export const W = 1080, H = 1920;
const fontsReady = Promise.all(xsFontFaces.map(([family, url, weight, style]) => loadFont({family, url: staticFile(url), weight, style})));
const useFonts = () => {
  const [ok, setOk] = useState(false); const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { fontsReady.then(() => { setOk(true); continueRender(h); }); }, [h]);
  return ok;
};

type Clip = {
  f0: number; n: number; src: number; file: string | null; s: number; top: number; cx: number[]; tops?: number[];
  bw: boolean; sw?: number; sh?: number; enter: string | null; float?: boolean; zoom?: number;
};
type Word = {t: string; f: number; c: string};
type Cap = {f0: number; f1: number; lines: Word[][]; yk?: number[][]; font?: string; preset?: TextPresetId};
type Ev = {
  kind: string; f0: number; f1: number; color?: string; text?: string; pts?: number[][]; rx?: number; ry?: number;
  src?: string; size?: number; from_?: number; mode?: string; y?: number; x?: number;
  rot?: number; flip?: boolean; anim?: 'type' | 'pop' | 'fade' | 'poori' | 'vipfx' | 'se'; shake?: boolean | number;
  hueShift?: number; italic?: boolean; outline?: boolean; dim?: number; feather?: number;
  glowColor?: string; noCamFx?: boolean; minY?: number;
  font?: string; shine?: number; width?: number; opacity?: number; count?: number; drain?: boolean; boost?: boolean;
  echo?: boolean; intensity?: number;
  preset?: TextPresetId; dir?: 'down' | 'up' | 'left' | 'right';
  fromScale?: number; toScale?: number; angle?: number;
  pack?: 'bluegreen' | 'purplegold'; n?: number;
  freq?: number; mag?: number; flicker?: number;
};
export type FData = {
  name: string; fps: number; frames: number; src: string; audio: string;
  clips: Clip[]; caps: Cap[]; ev: Ev[]; capY: number;
  capStyle?: {italic?: boolean; size?: number; font?: string; shine?: number; preset?: TextPresetId};
};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const smoothstep = (x: number) => { const c = Math.max(0, Math.min(1, x)); return c * c * (3 - 2 * c); };

// Subtle organic handheld/text float (matches tutorial BCC+Camera Shake: Translation 2.0, Rotation 2.0, Speed 70)
const floatXYR = (t: number, seed = 0, ampPx = 2.0, ampDeg = 0.28) => ({
  x: ampPx * (0.65 * Math.sin(t * 2.3 + seed * 1.7) + 0.35 * Math.cos(t * 4.1 + seed)),
  y: ampPx * (0.65 * Math.cos(t * 1.9 + seed * 2.3) + 0.35 * Math.sin(t * 3.7 + seed)),
  r: ampDeg * Math.sin(t * 1.7 + seed * 3.1),
});

// Exact tutorial 4-keyframe elastic Pop-Bounce (08:42-09:05, Easy Ease stretched to 0.25 s):
// 0 ms: 40% -> 83 ms: 150% -> 183 ms: 90% -> 250 ms: 100% (peak clamped when maxPeak < 1.5 so wide lines stay inside frame)
const popScale = (t: number, maxPeak = 1.5) => {
  const peak = Math.min(1.5, maxPeak);
  if (t <= 0) return 0.40;
  if (t < 0.083) return 0.40 + (peak - 0.40) * smoothstep(t / 0.083);
  if (t < 0.183) return peak + (0.90 - peak) * smoothstep((t - 0.083) / 0.100);
  if (t < 0.250) return 0.90 + (1.00 - 0.90) * smoothstep((t - 0.183) / 0.067);
  return 1.00;
};


// deagzzz head tracking: caption top follows the speaker's face (builder writes yk = [[frame, y], ...])
const capTop = (c: Cap, f: number, dflt: number): number => {
  if (!c.yk || !c.yk.length) return dflt;
  if (c.yk.length === 1) return c.yk[0][1];
  return interpolate(f, c.yk.map((k) => k[0]), c.yk.map((k) => k[1]), {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
};

// vipfx / poori preset entrance (scale + opacity) from the pack XML keyframes; shared by Action and Captions
const presetEnter = (preset: TextPresetId, t: number, dur: number, maxPopPeak: number): {sc: number; op: number} => {
  let sc = 1; let op = 1;
  // Exact vipfx XML & preset_poori.xml scale & opacity curves per text layer!
  if (preset === 'vipfx_text_popup') {
    // Texts L0: scale 1.055->1.391 (0.76->1.0) over 0.325s via elastic(0.3580729, 1.0, 0.0, 0.56369483)
    const p = clamp01(t / Math.min(0.325, Math.max(0.18, dur * 0.30)));
    sc = lerp(0.76, 1.0, elasticEase(p, 0.3580729, 0.135));
    op = clamp01(t / 0.11);
  } else if (preset === 'vipfx_text_scale' || preset === 'vipfx_text') {
    // Texts L1: scale 0.65->1.00 over 37% (EASE_VIPFX_SCALE_UP), hold to 75%, then 1.00->0.68 (EASE_VIPFX_SCALE_DOWN)
    const pUp = clamp01(t / Math.max(0.20, dur * 0.3708));
    const pDn = clamp01((t - dur * 0.7546) / Math.max(0.14, dur * 0.2454));
    sc = t < dur * 0.7546 ? lerp(0.65, 1.0, EASE_VIPFX_SCALE_UP(pUp)) : lerp(1.0, 0.68, EASE_VIPFX_SCALE_DOWN(pDn));
    op = clamp01(t / Math.max(0.08, dur * 0.11));
  } else if (preset === 'vipfx_text_money') {
    // Texts L4: giant slam-down elastic 2.224->1.404 (1.55->1.00) over 0.458s via elastic(0.35416666, 1.0, 0.0, 1.0)
    const p = clamp01(t / Math.min(0.458, Math.max(0.22, dur * 0.28)));
    const peakStart = Math.min(1.52, maxPopPeak);
    sc = lerp(peakStart, 1.0, elasticEase(p, 0.35416666, 0.14));
    op = Math.min(1, t / 0.04 + 0.6);
  } else if (preset === 'vipfx_text_colorchange') {
    // Texts L3: scale 0.87->1.00 over 58% via cubicBezier(0, 0, 0.44641986, 1)
    sc = lerp(0.87, 1.0, EASE_VIPFX_COLOR_SCALE(clamp01(t / Math.max(0.22, dur * 0.5828))));
    op = 1;
  } else if (preset === 'vipfx_text_texture') {
    // Texts L6: scale 0.87->1.00 over 75% via cubicBezier(0, 0, 0.7448, 1)
    sc = lerp(0.87, 1.0, EASE_TEXT_ZOOM_74(clamp01(t / Math.max(0.22, dur * 0.7475))));
    op = 1;
  } else if (preset === 'vipfx_text_fade' || preset === 'vipfx_text_realization' || preset === 'vipfx_text_stroke') {
    sc = 1.0;
    op = 1;
  } else if (preset === 'poori_text_blue_pop') {
    // L45: scale 0.379->0.923 (0.41->1.0) over 0.492s via elastic(0.31705728, 1.0, 0.12849265, 1.0)
    const p = clamp01(t / Math.min(0.492, Math.max(0.24, dur * 0.35)));
    sc = lerp(0.41, 1.0, elasticEase(p, 0.31705728, 0.12849265));
    op = Math.min(1, t / 0.05 + 0.5);
  } else if (preset === 'poori_text_orange') {
    // L39: scale 0.643->0.999 over 0.492*dur via cubicBezier(0,0,0.15583333,1)
    const p = clamp01(t / Math.max(0.22, dur * 0.4923));
    sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_16(p));
    op = 1;
  } else if (preset === 'poori_text_red_stroke') {
    // L46: scale 0.643->0.999 over 0.459*dur via cubicBezier(0,0,0.51,1), fade-in 0.12*dur
    const p = clamp01(t / Math.max(0.22, dur * 0.4591));
    sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_51(p));
    op = clamp01(t / Math.max(0.10, dur * 0.12));
  } else if (preset === 'poori_text_pink') {
    // L43: scale 0.529->1.000 over 0.417*dur via cubicBezier(0,0,0.74,1), fade-in 0.10*dur
    const p = clamp01(t / Math.max(0.22, dur * 0.4174));
    sc = lerp(0.529, 1.0, EASE_TEXT_ZOOM_74(p));
    op = clamp01(t / Math.max(0.09, dur * 0.10));
  } else if (preset === 'poori_text_gold_aura' || preset === 'poori_text_green_stroke') {
    // Group 1/2 callout titles: snappy pop-settle
    sc = popScale(t, Math.min(1.22, maxPopPeak));
    op = Math.min(1, t / 0.06 + 0.45);
  } else {
    // L40, L41, L42, L44: scale 0.643->0.999 over 0.459*dur via cubicBezier(0,0,0.74,1)
    const p = clamp01(t / Math.max(0.24, dur * 0.4591));
    sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_74(p));
    op = clamp01(t / Math.max(0.10, dur * 0.12));
  }
  return {sc, op};
};

// Speech captions: soft per-word fade-in (~0.10 s), smooth Easy Ease scale-in (93% -> 100%), subtle organic float, clean exit fade-out
const Captions: React.FC<{d: FData}> = ({d}) => {
  const f = useCurrentFrame();
  const c = d.caps.find((x) => f >= x.f0 && f < x.f1);
  if (!c || d.ev.some((e) => e.kind === 'action' && e.y === undefined && f >= e.f0 && f < e.f1)) return null;
  const preset = c.preset ?? d.capStyle?.preset;
  const baseSt = resolveFont(c.font ?? d.capStyle?.font, XS_DEFAULT);
  const st0: XSStyle = {
    ...baseSt,
    size: d.capStyle?.size ?? baseSt.size,
    shine: d.capStyle?.shine ?? baseSt.shine,
  };
  const t = (f - c.f0) / d.fps;
  const rem = (c.f1 - f) / d.fps;
  const dur = (c.f1 - c.f0) / d.fps;
  const st = preset ? resolvePooriStyle(preset, st0, t, dur) : st0;
  const lineItalic = Boolean(d.capStyle?.italic);
  const isSePreset = Boolean(preset && preset.startsWith('se_text'));
  // Scale-in: Speed Edits text_anim.xml uses clean steady scale (1.0) with soft 0.175s per-word opacity fade-in;
  // legacy poori/vipfx presets keep subtle 0.91->1.00 push.
  // vipfx / poori presets: each caption plays its preset's own pack-XML entrance (pop-up elastic, scale up/down, money slam, ...)
  const pe = preset && !isSePreset && c.f0 >= d.fps ? presetEnter(preset, t, dur, 1.4) : {sc: 1, op: 1};
  const scIn = (c.f0 < d.fps || isSePreset)
    ? 1.0
    : preset
      ? pe.sc
      : 0.93 + 0.07 * smoothstep(t / 0.26);
  const scDrift = isSePreset ? 1.0 : 1 + Math.min(0.03, 0.02 * t);
  // Exit fade-out: text_anim.xml fades out cleanly over final ~0.17s (no blur smear for se_text)
  const exitDur = isSePreset ? 0.15 : 0.12;
  const exitO = dur > 0.36 ? Math.min(1, rem / exitDur) : 1;
  const exitBlur = !isSePreset && exitO < 0.99 ? (1 - exitO) * 3.5 : 0;
  // Subtle organic float (Limes captions track head cleanly with minimal jitter)
  const fl = f >= d.fps ? floatXYR(t, c.f0, isSePreset ? 0.9 : 1.8, isSePreset ? 0.10 : 0.22) : {x: 0, y: 0, r: 0};
  const wordFadeFrames = Math.max(2, Math.round((isSePreset ? 0.14 : 0.10) * d.fps));
  const fit = Math.min(...c.lines.map((x) => lineFit(x.map((w) => w.t), st)));

  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: capTop(c, f, d.capY), opacity: exitO * pe.op,
        filter: exitBlur > 0.15 ? `blur(${exitBlur.toFixed(1)}px)` : undefined,
        transform: `translate(${fl.x.toFixed(1)}px, ${fl.y.toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${(scIn * scDrift).toFixed(4)})`,
        transformOrigin: '50% 45%',
      }}>
      {c.lines.map((l, i) => (
        <XSLine
          key={i} t={t} dur={dur} st={st0} seed={c.f0 + i} fitOverride={fit} italic={lineItalic} preset={preset}
          gs={l.map((w) => {
            const wp = f < w.f ? 0 : Math.min(1, (f - w.f + 1) / wordFadeFrames);
            return {t: w.t, c: w.c, o: wp, b: wp > 0 && wp < 1 ? 2.2 * (1 - wp) : 0};
          })}
        />
      ))}
    </div>
  );
};

// Action / emphasis caption: supports anim: 'type' | 'pop' | 'fade' | 'poori' and exact poori text presets (`e.preset`)
const Action: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const t = f / d.fps;
  const dur = n / d.fps;
  const rem = (n - f) / d.fps;
  const preset = e.preset;
  const sp = preset ? POORI_TEXT_PRESETS[preset] : undefined;
  const anim = e.anim ?? (preset ? (preset.startsWith('se_text') ? 'se' : preset.startsWith('vipfx_') ? 'vipfx' : 'poori') : 'type');
  const italic = e.italic ?? (sp ? sp.italic : true);
  const outline = Boolean(e.outline) || Boolean(sp?.strokePx);
  const baseSt = resolveFont(e.font, XS_DEFAULT);
  const st0: XSStyle = {...baseSt, size: e.size ?? Math.round(baseSt.size * 1.10), shine: e.shine ?? baseSt.shine};
  const st = preset ? resolvePooriStyle(preset, st0, t, dur) : st0;
  const text = e.text ?? '';
  const color = e.color ?? (sp ? sp.defaultColor : 'yellow');

  const toks = anim === 'type' ? text.split('') : text.split(' ');
  const gapEm = anim === 'type' ? 0 : st.gap;
  const baseFit = lineFit(toks, st, gapEm, 1.07);
  const renderedW = measureLineWidth(toks, st, gapEm) * baseFit;
  const maxPopPeak = Math.min(1.5, Math.max(1.16, (1080 - 72) / Math.max(1, renderedW)));

  let sc = 1;
  let op = 1;
  if (anim === 'se' && preset) {
    // Speed Edits text_anim.xml: crisp steady scale (subtle slide/blur on se_text4/outro), clean opacity fade-out over final 0.17s
    sc = preset === 'se_text4' ? lerp(0.88, 1.0, EASE_SNAP_OUT(clamp01(t / 0.20))) : 1.0;
    op = preset === 'se_text5' ? 1.0 : clamp01(t / 0.12);
  } else if ((anim === 'vipfx' || anim === 'poori') && preset) {
    ({sc, op} = presetEnter(preset, t, dur, maxPopPeak));
  } else if (anim === 'pop') {
    sc = popScale(t, maxPopPeak);
    op = Math.min(1, t / 0.05 + 0.40);
  } else if (anim === 'fade') {
    sc = 0.90 + 0.10 * smoothstep(t / 0.28);
    op = smoothstep(t / 0.18);
  } else {
    sc = 1 + Math.min(0.04, 0.03 * t);
  }
  if (dur > 0.45) op *= Math.min(1, rem / 0.14);

  // Tutorial S_Shake on exclamation text (Amplitude 0.30 -> 0.00, Frequency 20 Hz, Motion Blur)
  let sx = 0, sy = 0, sBlur = 0;
  if (e.shake) {
    const amp = (typeof e.shake === 'number' ? e.shake : 1.0) * 18 * Math.max(0, 1 - t / Math.max(0.25, dur));
    sx = amp * Math.sin(t * 20 * Math.PI * 2 * 0.37 + e.f0);
    sy = amp * Math.cos(t * 20 * Math.PI * 2 * 0.53 + e.f0 * 1.7);
    sBlur = Math.min(4.5, amp * 0.22);
  }

  // Subtle organic float
  const fl = (e.f0 + f) >= d.fps ? floatXYR(t, e.f0 + 19, 2.0, 0.30) : {x: 0, y: 0, r: 0};
  const hueDeg = e.hueShift ? e.hueShift * Math.min(1, t / Math.max(0.2, dur)) : 0;

  // Position: tracked pts (face-tracked Null) or static (x, y)
  const pt = e.pts ? e.pts[Math.min(e.pts.length - 1, f)] : null;
  const posX = pt ? pt[0] - W / 2 : (e.x !== undefined ? e.x - W / 2 : 0);
  const posY = pt ? pt[1] : (e.y ?? d.capY);

  // Build glyphs (Fade Up Characters for 'type', full words for 'pop'/'fade'/'poori')
  // For L40/L42/L44 texttransform presets, reveal words progressively via XML end curve
  const rate = 30 / d.fps;
  const useTextTransform = (anim === 'poori' || anim === 'vipfx') && (
    preset === 'poori_text_wave_pink' || preset === 'poori_text_rainbow' || preset === 'poori_text_fire'
    || preset === 'vipfx_text_fade' || preset === 'vipfx_text_colorchange' || preset === 'vipfx_text_realization'
    || preset === 'vipfx_text_texture' || preset === 'vipfx_text_stroke'
  );
  const wordsArr = text.split(' ');
  const isSeWordFade = anim === 'se' && preset && preset !== 'se_text5';
  const gs = anim === 'type'
    ? text.split('').map((ch, i) => ({
        t: ch,
        c: color,
        o: Math.max(0, Math.min(1, (f * rate - i + 1) / 2.2)),
        outline,
      }))
    : isSeWordFade
      ? wordsArr.map((w, i) => {
          const wStart = i * 0.16;
          const wo = clamp01((t - wStart) / 0.175);
          return {t: w, c: color, o: wo, outline};
        })
      : useTextTransform
      ? wordsArr.map((w, i) => {
          const pRev = clamp01(t / Math.max(0.22, dur * 0.45));
          const revEnd = clamp01(lerp(0.18, 1.0, preset === 'vipfx_text_fade' ? EASE_VIPFX_FADE_TT(pRev) : pRev));
          const wPos = (i + 0.5) / Math.max(1, wordsArr.length);
          const wo = clamp01((revEnd - wPos + 0.24) / 0.24);
          return {t: w, c: color, o: wo, outline};
        })
      : wordsArr.map((w) => ({t: w, c: color, o: 1, outline}));

  return (
    <div
      style={{
        position: 'absolute', left: 0, width: W, top: posY, opacity: op,
        transform: `translate(${(posX + sx + fl.x).toFixed(1)}px, ${(sy + fl.y).toFixed(1)}px) rotate(${fl.r.toFixed(2)}deg) scale(${sc.toFixed(4)})`,
        transformOrigin: '50% 45%',
        filter: sBlur > 0.25 ? `blur(${sBlur.toFixed(1)}px)` : undefined,
      }}>
      <XSLine t={t} dur={dur} st={st0} gs={gs} gap={anim === 'type' ? 0 : st.gap} seed={e.f0} fitOverride={baseFit} italic={italic} hueDeg={hueDeg} preset={preset} glowColor={e.glowColor} />
    </div>
  );
};


export {useFonts, fontsReady, floatXYR, popScale, capTop, presetEnter, Captions, Action, clamp, smoothstep};
export type {Clip, Word, Cap, Ev};
