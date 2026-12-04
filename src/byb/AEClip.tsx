// "AE" style: full 9:16, After-Effects-grade finishing for Backyard Breaks pulls (user 2026-12-04: "new editing style… full 9:16
// shorts… videos edited using Adobe After Effects… highest quality, non slop"). What makes it read as AE work rather than template slop
// (see vault "02 Style Guide/AE full-frame style.md"):
//  - footage fills the whole 9:16 frame (cover fit, no panel / blurred backdrop); a virtual camera moves on eased keyframes
//    (quint in-out, never linear), with a slow 1–3 % creep while holding, and real sub-frame MOTION BLUR only while it moves fast
//  - ONE crash zoom per clip (6 f ease-in, 3 % pre-pullback, 4 % overshoot settle) into the hero card, then a FREEZE FRAME (baked by
//    kreek/prep_ae.py) with a rounded spotlight: surroundings dimmed, thin outline, one warm glow and one sheen sweep clipped to the card
//  - price counter in serif numerals (counts up 0.5 s, then holds ≥ 1 s), one white flash + one light leak on the reveal (≤ 3 full-frame hits)
//  - text: blur-slide reveals (y 0.38 em + blur → 0 + opacity, one quint-out curve, 4 f word stagger); a two-font editorial title
//    (Inter caps + Instrument Serif italic) that demotes to a small label after the hook; one accent colour
//  - cuts get a zoom-blur or directional (whip) blur; film grain, vignette; sfx placed on actions (whoosh on moves, riser into the
//    reveal, impact on the freeze, register on the price); music 15 dB under the hosts
// Props: src/byb/ae/<name>.json from kreek/prep_ae.py (+ the cfg "ae" block).
import {loadFont} from '@remotion/fonts';
import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import cade from './ae/cade.json';
import warriors from './ae/warriors.json';

loadFont({family: 'Inter', url: staticFile('fonts/inter-latin-800-normal.woff2'), weight: '800'});
loadFont({family: 'Inter', url: staticFile('fonts/inter-latin-700-normal.woff2'), weight: '700'});
loadFont({family: 'Instrument Serif', url: staticFile('fonts/instrument-serif-latin-400-italic.woff2'), weight: '400', style: 'italic'});

type Cam = [number, number, number, number, 'cut' | 'ease' | 'crash'];   // [t, source cx, source cy, zoom (1 = cover), move]
type W = {t: string; a: number; b: number};
export type AE = {
  name: string; dur: number; src_wh: [number, number]; cuts: number[]; words: W[]; hl: string[];
  cam: Cam[];
  cut_fx?: ('zoom' | 'whip')[];                                         // per cut, default alternates zoom / whip
  title: [string, string, number];                                      // [caps line, serif italic line, demote time]
  spot?: [number, number, number, number, number, number, number][];    // [t0, t1, cx, cy, w, h, rotation deg] in source px
  price?: [number, number, string, string];                             // [t0, t1, "$27,000", label]
  flash?: number[]; leak?: number[];
  blur?: [number, number, number, number, number, number][];          // [t0, t1, x, y, w, h] source px: blur mask (stream chat / UI), tracks the camera
  end: [string, string];                                                // end lower third [line, handle]
  music: string; music_gain?: number; sfx?: [number, string, number][];
};
export const AECLIPS: Record<string, AE> = {cade, warriors} as unknown as Record<string, AE>;

const FPS = 60, WD = 1080, HT = 1920, ACC = '#F2C14E';
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const quintOut = (x: number) => 1 - Math.pow(1 - x, 5);
const quintInOut = (x: number) => (x < 0.5 ? 16 * x ** 5 : 1 - Math.pow(-2 * x + 2, 5) / 2);
const cubicIn = (x: number) => x * x * x;
const c01 = (x: number) => Math.max(0, Math.min(1, x));
const norm = (t: string) => t.replace(/[^A-Za-z0-9$]/g, '').toUpperCase();

/** camera state at time s: eased keyframe chain + hold creep */
const camAt = (P: AE, s: number) => {
  const K = P.cam; let cx = K[0][1], cy = K[0][2], z = K[0][3], last = K[0][0];
  for (let i = 1; i < K.length; i++) {
    const [t, x, y, zz, mode] = K[i];
    if (mode === 'crash') {
      if (s < t - 0.12) break;
      if (s < t) { z = z * (1 - 0.03 * quintInOut(c01((s - (t - 0.12)) / 0.12))); last = t; continue; }   // pre-pullback
      const k = c01((s - t) / 0.1), ki = cubicIn(k);
      const zIn = z * 0.97 + (zz * 1.04 - z * 0.97) * ki;
      const settle = c01((s - t - 0.1) / 0.09);
      cx = cx + (x - cx) * ki; cy = cy + (y - cy) * ki;
      z = s < t + 0.1 ? zIn : zz * 1.04 + (zz - zz * 1.04) * quintOut(settle); last = t + 0.19;
      continue;
    }
    if (s < t) break;
    if (mode === 'cut') { cx = x; cy = y; z = zz; last = t; continue; }
    const k = quintInOut(c01((s - t) / 0.6));
    cx = cx + (x - cx) * k; cy = cy + (y - cy) * k; z = z + (zz - z) * k; last = t + 0.6;
  }
  const creep = 1 + Math.min(0.03, Math.max(0, s - last) * 0.01);
  return {cx, cy, z: z * creep};
};
/** source px -> screen transform for a camera state (cover fit, clamped so no edge ever shows) */
const xf = (P: AE, c: {cx: number; cy: number; z: number}) => {
  const [SW, SH] = P.src_wh; const sc = Math.max(WD / SW, HT / SH) * Math.max(1, c.z);
  const hw = WD / 2 / sc, hh = HT / 2 / sc;
  const cx = Math.min(Math.max(c.cx, hw), SW - hw), cy = Math.min(Math.max(c.cy, hh), SH - hh);
  return {sc, tx: WD / 2 - cx * sc, ty: HT / 2 - cy * sc};
};

/** blur-slide word reveal (shotcraft typography/blur-slide): y, blur, opacity on one quint-out curve */
const Reveal: React.FC<{text: string; start: number; s: number; size: number; style?: React.CSSProperties; stagger?: number; dy?: number; blur?: number; accent?: Set<string>}> =
  ({text, start, s, size, style, stagger = 4 / FPS, dy = 0.38, blur = 14, accent}) => <>
    {text.split(' ').map((w, i) => { const p = quintOut(c01((s - start - i * stagger) / (22 / FPS)));
      return <span key={i} style={{display: 'inline-block', marginRight: '0.26em', opacity: p, transform: `translateY(${(1 - p) * dy * size}px)`,
        filter: p < 0.99 ? `blur(${((1 - p) * blur).toFixed(1)}px)` : undefined, color: accent?.has(norm(w)) ? ACC : undefined, ...style}}>{w}</span>; })}</>;

export const AEClip: React.FC<{clip: string}> = ({clip}) => {
  const P = AECLIPS[clip];
  const f = useCurrentFrame(), s = f / FPS;
  const src = staticFile(`byb3/${P.name}_src.mp4`);
  // ---- camera + motion blur (sub-frame samples over a 180° shutter, only when the frame actually moves)
  const c0 = camAt(P, s), T0 = xf(P, c0);
  const samples: {sc: number; tx: number; ty: number}[] = [T0];
  const cPrev = xf(P, camAt(P, s - 0.5 / FPS));
  const disp = Math.abs(cPrev.tx - T0.tx) + Math.abs(cPrev.ty - T0.ty) + Math.abs(cPrev.sc - T0.sc) * 900;
  const nS = Math.min(8, Math.floor(disp / 3));
  for (let i = 1; i <= nS; i++) samples.push(xf(P, camAt(P, s - (0.5 / FPS) * (i / nS))));
  // ---- cut transitions: zoom blur / directional whip, ±0.13 s around each cut
  const fxs = P.cut_fx ?? P.cuts.map((_, i) => (i % 2 ? 'whip' : 'zoom'));
  let trS = 1, trB = 0, trX = 0, trDir = 0;
  P.cuts.forEach((tc, i) => { const k = 1 - Math.abs(s - tc) / 0.13; if (k <= 0) return; const e = k * k;
    if (fxs[i] === 'zoom') { trS = 1 + 0.2 * e; trB = 22 * e; } else { trX = (s < tc ? -1 : 1) * -420 * e * (i % 2 ? 1 : -1); trDir = 46 * e; } });
  // ---- impact hits
  const flashA = (P.flash ?? []).reduce((m, t) => Math.max(m, interpolate(s, [t - 0.5 / FPS, t, t + 2 / FPS, t + 9 / FPS], [0, 0.45, 0.3, 0], clamp)), 0);
  const leak = (P.leak ?? []).reduce((m, t) => Math.max(m, interpolate(s, [t - 0.05, t + 0.12, t + 0.75], [0, 1, 0], clamp)), 0);
  const leakT = (P.leak ?? [0]).find((t) => s >= t - 0.05 && s < t + 0.75) ?? 0;
  // ---- spotlight on the frozen card
  const sp = (P.spot ?? []).find(([t0, t1]) => s >= t0 - 0.05 && s < t1 + 0.25);
  const spA = sp ? Math.min(quintOut(c01((s - sp[0]) / 0.22)), 1 - quintOut(c01((s - sp[1]) / 0.25))) : 0;
  // ---- captions: 1–3 word chunks, blur-slide in
  const chunks: W[][] = []; let cur: W[] = [];
  P.words.forEach((w, i) => { if (!w.t) return; cur.push(w); const nx = P.words[i + 1];
    if (/[.,!?]$/.test(w.t) || cur.length >= 3 || !nx || nx.a - w.b > 0.35 || P.cuts.some((c) => w.b <= c && nx.a >= c)) { chunks.push(cur); cur = []; } });
  const ci = chunks.findIndex((c, i) => s >= c[0].a - 0.04 && (i === chunks.length - 1 || s < chunks[i + 1][0].a - 0.04));
  const chunk = ci >= 0 && s <= chunks[ci][chunks[ci].length - 1].b + 0.35 ? chunks[ci] : null;
  const hl = new Set(P.hl);
  // ---- title (hook) -> demotes to a small label
  const [tCaps, tSerif, tDem] = P.title;
  const dem = quintInOut(c01((s - tDem) / 0.5));
  const endT = P.dur - 2.6;
  const mg = P.music_gain ?? 0.12;
  const sfx: [number, string, number][] = [
    ...P.cuts.map((t): [number, string, number] => [t - 0.12, 'kreek/music/whoosh.mp3', 0.32]),
    ...P.cam.filter((k) => k[4] === 'crash').map((k): [number, string, number] => [k[0] - 0.14, 'res/swoosh.mp3', 0.45]),
    ...(P.sfx ?? [])];
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden', fontFamily: 'Inter'}}>
    <svg width="0" height="0" style={{position: 'absolute'}}><defs>
      <filter id="dirblur"><feGaussianBlur stdDeviation={`${trDir.toFixed(1)} 0`} /></filter>
      <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={Math.floor(f / 2) % 9} /><feColorMatrix type="saturate" values="0" /></filter>
    </defs></svg>
    {/* footage: cover-fit virtual camera, motion-blur samples stacked with equal weights (1/(i+1)) */}
    <AbsoluteFill style={{transform: `translateX(${trX}px) scale(${trS})`, filter: trB > 0.5 ? `blur(${trB.toFixed(1)}px)` : trDir > 0.5 ? 'url(#dirblur)' : undefined}}>
      {samples.map((T, i) => <AbsoluteFill key={i} style={{opacity: 1 / (i + 1)}}>
        <OffthreadVideo src={src} muted style={{position: 'absolute', left: 0, top: 0, width: P.src_wh[0], height: P.src_wh[1], transformOrigin: '0 0',
          transform: `translate(${T.tx}px, ${T.ty}px) scale(${T.sc})`, filter: 'contrast(1.05) saturate(1.06)'}} />
      </AbsoluteFill>)}
    </AbsoluteFill>
    {/* spotlight: dim everything but the card (rounded, rotated rect), thin outline, one warm glow, one sheen sweep */}
    {sp && spA > 0 && (() => { const [t0, , cx, cy, w, h, rot] = sp; const x = T0.tx + cx * T0.sc, y = T0.ty + cy * T0.sc, ww = w * T0.sc, hh = h * T0.sc;
      const sheen = c01((s - t0 - 0.3) / 0.55);
      return <div style={{position: 'absolute', left: x - ww / 2, top: y - hh / 2, width: ww, height: hh, transform: `rotate(${rot}deg)`, borderRadius: 26,
        boxShadow: `0 0 0 4000px rgba(6,6,10,${0.62 * spA}), 0 0 ${60 * spA}px ${8 * spA}px rgba(242,193,78,${0.42 * spA})`, border: `3px solid rgba(255,255,255,${0.85 * spA})`, overflow: 'hidden'}}>
        {sheen > 0 && sheen < 1 && <div style={{position: 'absolute', top: -hh, left: -ww + sheen * ww * 3, width: ww * 0.35, height: hh * 3, transform: 'rotate(18deg)',
          background: 'linear-gradient(90deg, transparent, rgba(255,255,255,0.28), transparent)'}} />}
      </div>; })()}
    {/* blur masks over stream UI / chat (tracks the camera, like a tracked mask + blur in AE) */}
    {(P.blur ?? []).filter(([t0, t1]) => s >= t0 && s < t1).map(([, , x, y, w, h], i) => <div key={i} style={{position: 'absolute', left: T0.tx + x * T0.sc, top: T0.ty + y * T0.sc,
      width: w * T0.sc, height: h * T0.sc, backdropFilter: 'blur(26px) brightness(0.8)', WebkitBackdropFilter: 'blur(26px) brightness(0.8)'}} />)}
    {/* grade finish: vignette + grain */}
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(0,0,0,0.42) 100%)'}} />
    <AbsoluteFill style={{opacity: 0.07, mixBlendMode: 'overlay'}}><svg width={WD} height={HT}><rect width={WD} height={HT} filter="url(#grain)" /></svg></AbsoluteFill>
    {leak > 0 && <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.55 * leak,
      background: `radial-gradient(circle at ${70 - (s - leakT) * 40}% ${30 + (s - leakT) * 20}%, rgba(255,160,70,0.95), rgba(255,90,40,0.35) 30%, transparent 62%)`}} />}
    {/* top scrim so the title reads on any footage */}
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0.0) 26%)'}} />
    {/* title: caps line + serif italic line, blur-slide in, then demotes to a small label at the top */}
    <div style={{position: 'absolute', left: 0, width: WD, top: 190, textAlign: 'center', transformOrigin: '50% 0', transform: `translateY(${-80 * dem}px) scale(${1 - 0.45 * dem})`}}>
      <div style={{fontWeight: 800, fontSize: 50, letterSpacing: '0.14em', color: '#fff', textShadow: '0 4px 24px rgba(0,0,0,.5)'}}><Reveal text={tCaps} start={0.05} s={s} size={50} /></div>
      <div style={{fontFamily: 'Instrument Serif', fontStyle: 'italic', fontSize: 118, lineHeight: 1.0, color: '#fff', marginTop: 4, textShadow: '0 6px 30px rgba(0,0,0,.55)'}}>
        <Reveal text={tSerif} start={0.25} s={s} size={118} stagger={5 / FPS} /></div>
    </div>
    {/* price counter (serif numerals) + label pill */}
    {P.price && s >= P.price[0] && s < P.price[1] + 0.3 && (() => { const [t0, t1, val, label] = P.price;
      const k = quintOut(c01((s - t0) / 0.5)), out = 1 - quintOut(c01((s - t1) / 0.3)), num = parseInt(val.replace(/[^0-9]/g, ''), 10);
      const shown = '$' + Math.round(num * k).toLocaleString('en-US') + (val.endsWith('+') ? '+' : '');
      return <div style={{position: 'absolute', left: 0, width: WD, top: 330, textAlign: 'center', opacity: out}}>
        <div style={{fontFamily: 'Instrument Serif', fontStyle: 'italic', fontSize: 168, color: '#fff', lineHeight: 1, textShadow: `0 0 ${40 * k}px rgba(242,193,78,.55), 0 8px 30px rgba(0,0,0,.6)`,
          transform: `translateY(${(1 - quintOut(c01((s - t0) / 0.35))) * 40}px)`, filter: s - t0 < 0.3 ? `blur(${(1 - c01((s - t0) / 0.3)) * 12}px)` : undefined}}>{shown}</div>
        <div style={{display: 'inline-block', marginTop: 14, padding: '10px 26px', borderRadius: 40, background: 'rgba(242,193,78,0.95)', color: '#14110a', fontWeight: 800, fontSize: 30,
          letterSpacing: '0.16em', opacity: c01((s - t0 - 0.3) / 0.2)}}>{label}</div>
      </div>; })()}
    {/* captions: 1–3 words, blur-slide, accent on key words, soft shadow (no thick stroke) */}
    {chunk && <div style={{position: 'absolute', left: 60, right: 60, top: 1420, textAlign: 'center', fontWeight: 800, fontSize: 76, lineHeight: 1.08, color: '#fff',
      textShadow: '0 4px 18px rgba(0,0,0,.65), 0 0 2px rgba(0,0,0,.8)', textTransform: 'uppercase', letterSpacing: '-0.01em'}}>
      <Reveal text={chunk.map((w) => w.t.replace(/[.,!?]$/, '')).join(' ')} start={chunk[0].a - 0.04} s={s} size={76} stagger={3 / FPS} blur={12} accent={hl} /></div>}
    {/* end lower third */}
    {s >= endT && <div style={{position: 'absolute', left: 70, right: 70, top: 300, padding: '22px 30px', borderRadius: 28, background: 'rgba(10,10,14,0.55)', backdropFilter: 'blur(14px)',
      border: '1px solid rgba(255,255,255,0.18)', opacity: quintOut(c01((s - endT) / 0.3)), transform: `translateY(${(1 - quintOut(c01((s - endT) / 0.4))) * 30}px)`}}>
      <div style={{fontWeight: 800, fontSize: 46, color: '#fff', lineHeight: 1.15}}><Reveal text={P.end[0]} start={endT + 0.1} s={s} size={46} /></div>
      <div style={{fontWeight: 700, fontSize: 36, color: ACC, marginTop: 8}}><Reveal text={P.end[1]} start={endT + 0.45} s={s} size={36} /></div>
    </div>}
    <AbsoluteFill style={{background: `rgba(255,255,255,${flashA})`}} />
    {/* audio: hosts' real audio, music 15 dB under, sfx on actions */}
    <Sequence><OffthreadVideo src={src} style={{display: 'none'}} /></Sequence>
    <Audio src={staticFile(`tl/music/${P.music}.wav`)} volume={(fr) => mg * Math.min(1, fr / FPS / 0.3, (P.dur - fr / FPS) / 0.5)} loop />
    {sfx.filter(([t]) => t >= 0).map(([t, n, v], i) => <Sequence key={i} from={Math.round(t * FPS)}><Audio src={staticFile(n)} volume={v} /></Sequence>)}
  </AbsoluteFill>;
};
