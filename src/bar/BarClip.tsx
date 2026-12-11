// Bar style (user's reference, 2026-12-05; standing rules in vault/02 Style Guide/Bar style.md):
// black bars top and bottom, the footage as a 1080x1080 panel at y 420-1500, a static two-line white hook in the top bar ending
// in an Apple emoji (public/emoji-ios), and subtitles ONE word at a time over the middle of the video, rendered by the copied
// Speed Edit caption component (src/xs/XSCaptions.tsx, unchanged). Effects are camera-only: eased reframes and punch-ins with
// sub-frame motion blur, zoom-blur on cuts, one-beat full-frame colour tints. No self-made graphic elements (no pills, tag
// cards, wordmarks): only repo/user assets. Props: src/bar/<name>.json from kreek/bar_build.py.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Captions, useFonts} from '../xs/XSCaptions';
import type {FData} from '../xs/XSCaptions';
import {BARS} from './registry';
import {DzText} from '../dz/DzText';
import type {DzStyleId} from '../dz/DzText';

type Cam = [number, number, number, number, 'cut' | 'ease' | 'punch'];   // [t, source cx, cy, zoom (1 = cover the square), move]
export type Bar = {
  name: string; dur: number; src_wh: [number, number]; cuts: number[]; cam: Cam[];
  hook: string[]; emoji?: string;                 // two hook lines; emoji codepoint file in public/emoji-ios (e.g. '1f480')
  flash?: [number, string][];                     // one-beat full-frame tint [t, css colour]
  sfx?: ([number, string, number] | [number, string, number, number])[];   // [t, path, volume, optional length s]
  music?: string; music_gain?: number; cut_sfx?: number;
  logo?: string;                                  // only when the campaign brief requires a brand logo (Aspire): official file
  foot?: string;                                  // brief-required on-screen text, plain (Popdarts "GET POPDARTS FOR CHRISTMAS")
  foot_t?: number;                                // show the foot text only from this time (Marathon Phase 2: the closing line ends every clip)
  cap: Pick<FData, 'caps' | 'capY' | 'capStyle'>;
  pops?: ([number, number, string, number, number, number] | [number, number, string, number, number, number, number])[];   // image pop-ups [t0, t1, public path, centre x, top y, width, rotation deg?]
  dz?: [number, number, string, DzStyleId, number[] | null, number][];   // deagzzz-style captions [t0, t1, text, style, accent words, centre y] (src/dz)
  full?: boolean;                                 // full 9:16: the footage fills the frame, the hook sits on the video at the top
  snow?: number;                                  // vipfx snow overlay (public/xs/vipfx/snow.mp4, screen blend) from this time on (reference 2 end card)
};

const FPS = 60, WD = 1080;
// panel: the 1080x1080 square in the bars, or the whole 1080x1920 frame when the clip sets "full" (user 2026-12-11: full 9:16 version)
let PT = 420, PH = 1080;
const c01 = (x: number) => Math.max(0, Math.min(1, x));
const quintOut = (x: number) => 1 - Math.pow(1 - x, 5);
const cubicOut = (x: number) => 1 - Math.pow(1 - c01(x), 3);
/** Pop-up (user rule 2026-12-06): floats in and floats out, both ease-out; while held it drifts on a slow smooth float
 *  (no shake). In 0.42 s from 70 px below + fade + 0.88 scale; out 0.36 s rising 55 px + fade + 0.94 scale. */
const popStyle = (s: number, t0: number, t1: number): React.CSSProperties | null => {
  if (s < t0 || s > t1) return null;
  const kin = cubicOut((s - t0) / 0.42), kout = s > t1 - 0.36 ? cubicOut((s - (t1 - 0.36)) / 0.36) : 0;
  const fy = 7 * Math.sin(((s - t0) / 2.6) * 2 * Math.PI), fx = 3 * Math.sin(((s - t0) / 3.7) * 2 * Math.PI);
  return {opacity: kin * (1 - kout), transform: `translate(${fx.toFixed(2)}px, ${((1 - kin) * 70 - kout * 55 + fy).toFixed(2)}px) scale(${(0.88 + 0.12 * kin - 0.06 * kout).toFixed(4)})`};
};
const quintInOut = (x: number) => (x < 0.5 ? 16 * x ** 5 : 1 - Math.pow(-2 * x + 2, 5) / 2);

const camAt = (P: Bar, s: number) => {
  const K = P.cam; let cx = K[0][1], cy = K[0][2], z = K[0][3], last = K[0][0];
  for (let i = 1; i < K.length; i++) {
    const [t, x, y, zz, mode] = K[i]; if (s < t) break;
    if (mode === 'cut') { cx = x; cy = y; z = zz; last = t; continue; }
    const d = mode === 'punch' ? 0.22 : 0.55;
    const k = mode === 'punch' ? quintOut(c01((s - t) / d)) : quintInOut(c01((s - t) / d));
    cx = cx + (x - cx) * k; cy = cy + (y - cy) * k; z = z + (zz - z) * k; last = t + d;
  }
  return {cx, cy, z: z * (1 + Math.min(0.03, Math.max(0, s - last) * 0.01))};
};
const xf = (P: Bar, c: {cx: number; cy: number; z: number}) => {
  // zoom 1 = cover the square; below 1 the frame shrinks toward 'contain' (whole 16:9 title cards on black)
  const [SW, SH] = P.src_wh; const sc = Math.max(WD / SW, PH / SH) * Math.max(Math.min(WD / SW, PH / SH) / Math.max(WD / SW, PH / SH), c.z);
  const hw = WD / 2 / sc, hh = PH / 2 / sc;
  const cx = hw * 2 >= SW ? SW / 2 : Math.min(Math.max(c.cx, hw), SW - hw), cy = hh * 2 >= SH ? SH / 2 : Math.min(Math.max(c.cy, hh), SH - hh);
  return {sc, tx: WD / 2 - cx * sc, ty: PH / 2 - cy * sc};
};

export const BarClip: React.FC<{clip: string}> = ({clip}) => {
  const P = BARS[clip];
  PT = P.full ? 0 : 420; PH = P.full ? 1920 : 1080;
  const ok = useFonts();
  const f = useCurrentFrame(), s = f / FPS;
  const src = staticFile(`byb3/${P.name}_src.mp4`);
  const T0 = xf(P, camAt(P, s)), Tp = xf(P, camAt(P, s - 0.5 / FPS));
  const disp = Math.abs(Tp.tx - T0.tx) + Math.abs(Tp.ty - T0.ty) + Math.abs(Tp.sc - T0.sc) * 900;
  const nS = P.cam.some((k) => k[4] === 'cut' && Math.abs(s - k[0]) < 1.5 / FPS) ? 0 : Math.min(8, Math.floor(disp / 3));
  const samples = [T0]; for (let i = 1; i <= nS; i++) samples.push(xf(P, camAt(P, s - (0.5 / FPS) * (i / nS))));
  let trS = 1, trB = 0;
  P.cuts.forEach((tc) => { const k = 1 - Math.abs(s - tc) / 0.12; if (k > 0) { trS = 1 + 0.16 * k * k; trB = 16 * k * k; } });
  const fl = (P.flash ?? []).find(([t]) => s >= t && s < t + 0.3);
  const flA = fl ? 0.7 * (1 - c01((s - fl[0]) / 0.3)) : 0;
  const mg = P.music_gain ?? 0.07;
  const d: FData = {name: P.name, fps: FPS, frames: Math.round(P.dur * FPS), src: '', audio: '', clips: [], ev: [], ...P.cap};
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <div style={{position: 'absolute', left: 0, top: PT, width: WD, height: PH, overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${trS})`, filter: trB > 0.5 ? `blur(${trB.toFixed(1)}px)` : undefined}}>
        {samples.map((T, i) => <AbsoluteFill key={i} style={{opacity: 1 / (i + 1)}}>
          <OffthreadVideo src={src} muted style={{position: 'absolute', left: 0, top: 0, width: P.src_wh[0], height: P.src_wh[1], transformOrigin: '0 0',
            transform: `translate(${T.tx}px, ${T.ty}px) scale(${T.sc})`}} />
        </AbsoluteFill>)}
      </AbsoluteFill>
      {flA > 0 && fl && <AbsoluteFill style={{background: fl[1], mixBlendMode: 'multiply', opacity: flA}} />}
    </div>
    {/* hook: static, two centred white lines just above the video, Apple emoji at the end */}
    {ok && <div style={{position: 'absolute', left: 30, right: 30, bottom: P.full ? 1920 - 330 : 1920 - 396, textAlign: 'center', color: '#fff',
      textShadow: P.full ? '0 3px 10px rgba(0,0,0,.9), 0 0 3px rgba(0,0,0,.9)' : undefined,
      fontFamily: 'Montserrat', fontWeight: 800, lineHeight: 1.12, whiteSpace: 'nowrap',
      // each hook line stays on one line: shrink below 52 px for long lines (Montserrat 800 ~0.62 em per char, emoji ~1.2 em)
      fontSize: Math.min(52, Math.floor(1020 / (0.62 * Math.max(...P.hook.map((l, i) => l.length + (i === P.hook.length - 1 && P.emoji ? 2 : 0))))))}}>
      {P.hook.map((l, i) => <div key={i}>{l}{i === P.hook.length - 1 && P.emoji
        ? <Img src={staticFile(`emoji-ios/${P.emoji}.png`)} style={{height: '1em', marginLeft: 6, verticalAlign: '-0.14em'}} /> : null}</div>)}
    </div>}
    {P.snow !== undefined && s >= P.snow && <div style={{position: 'absolute', left: 0, top: PT, width: WD, height: PH, overflow: 'hidden', mixBlendMode: 'screen',
      opacity: Math.min(1, (s - P.snow) / 0.4)}}>
      <OffthreadVideo src={staticFile('xs/vipfx/snow.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} /></div>}
    {(P.pops ?? []).map(([t0, t1, img, x, y, w, rot], i) => { const st = popStyle(s, t0, t1); return st &&
      <Img key={'pop' + i} src={staticFile(img)} style={{position: 'absolute', left: x - w / 2, top: y, width: w, transformOrigin: '50% 50%',
        filter: 'drop-shadow(0 10px 22px rgba(0,0,0,.55))',
        WebkitMaskImage: 'linear-gradient(180deg, #000 82%, transparent 100%)', maskImage: 'linear-gradient(180deg, #000 82%, transparent 100%)', ...st,
        transform: `${st.transform} rotate(${rot ?? 0}deg)`}} />; })}
    {ok && !P.dz && <Captions d={d} />}
    {ok && (P.dz ?? []).map(([t0, t1, txt, st, acc, y], i) => s >= t0 && s < t1 &&
      <DzText key={'dz' + i} id={`c${i}`} text={txt} style={st} accent={acc ?? undefined} t={s - t0} dur={t1 - t0} y={y} />)}
    {P.logo && <Img src={staticFile(P.logo)} style={{position: 'absolute', left: (WD - 300) / 2, top: 1580, width: 300}} />}
    {ok && P.foot && s >= (P.foot_t ?? 0) && <div style={{position: 'absolute', left: 30, right: 30, top: P.logo ? 1700 : 1560, textAlign: 'center', color: '#fff',
      opacity: Math.min(1, (s - (P.foot_t ?? 0)) / 0.25),
      fontFamily: 'Montserrat', fontWeight: 800, fontSize: 50, lineHeight: 1.12}}>{P.foot}</div>}
    <OffthreadVideo src={src} style={{display: 'none'}} />
    {P.music && <Audio src={staticFile(`tl/music/${P.music}.wav`)} volume={(fr) => mg * Math.min(1, fr / FPS / 0.4, (P.dur - fr / FPS) / 0.6)} loop />}
    {[...P.cuts.map((t): [number, string, number, number?] => [t - 0.1, 'res/swoosh.mp3', P.cut_sfx ?? 0.2]), ...((P.sfx ?? []) as [number, string, number, number?][])].filter(([t]) => t >= 0)
      .map(([t, n, v, len], i) => <Sequence key={i} from={Math.round(t * FPS)} durationInFrames={len ? Math.round(len * FPS) : undefined}>
        <Audio src={staticFile(n)} volume={(fr) => len ? v * Math.min(1, (len * FPS - fr) / 12) : v} /></Sequence>)}
  </AbsoluteFill>;
};
