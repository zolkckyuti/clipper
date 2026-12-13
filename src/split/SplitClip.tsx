// Split style (friend's Ohnepixel reference "gm2_please_v5", user training 2026-12-08; vault "Reference 3 - Ohnepixel split").
// User 2026-12-08: streamer clips use the KreekCraft layout ("stack": 1080x1920, black hook bar, facecam above gameplay) with the
// friend's editing; the reference's own 1080x1440 layout is "split34". Streamer facecam fills the top panel, gameplay the bottom panel, with a thin light divider at the seam
// (rows 715-725, white at ~40 %). Every caption sits on the seam: deagzzz-style phrases (src/dz), *ASTERISK* narrator lines,
// an Apple emoji just above the text. Beats from the reference:
//   bw     gameplay freezes in black and white (a still of that frame) with a slow push, while the facecam keeps playing
//   hearts a row of Apple hearts at the top of the facecam drains red -> black over a beat
//   full   the facecam takes the whole frame, tight and slowly pushing in, with a small narrator line under the face
//   fade   the last 0.5 s fades to black
// Gameplay camera keys work like BarClip ([t, cx, cy, zoom, cut|punch|ease], zoom 1 = panel height), with zoom-blur on cuts.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {useFonts} from '../xs/XSCaptions';
import {DzText} from '../dz/DzText';
import type {DzStyleId} from '../dz/DzText';
import {SPLITS} from './registry';

type Cam = [number, number, number, number, 'cut' | 'ease' | 'punch'];
export type Split = {
  name: string; dur: number; src_wh: [number, number]; cuts: number[];
  face: [number, number, number, number];            // facecam box in the source [x, y, w, h]
  cam: Cam[];                                        // gameplay camera
  full?: ([number, number] | [number, number, number, number])[];   // facecam takes the whole frame [t0, t1, face cx, cy]
  bw?: [number, number, string][];                   // [t0, t1, still png]: black-and-white freeze of the gameplay panel
  hearts?: [number, number, number][];               // [t0, t1, count]: hearts drain from red to black across the beat
  dz: ([number, number, string, DzStyleId, number[] | null, number] | [number, number, string, DzStyleId, number[] | null, number, number, number])[];   // [t0, t1, text, style, accent, centre y, (build-up: phrase start, phrase end)]
  emo?: [number, number, string, number, number, number][];             // [t0, t1, emoji code, centre x, top y, width]
  flash?: [number, string][]; sfx?: ([number, string, number] | [number, string, number, number])[];
  music?: string; music_gain?: number; cut_sfx?: number; fade?: number;
  layout?: keyof typeof LAYOUTS; hook?: string[]; emoji?: string | string[];
  hook_style?: 'caps';   // reference 4: Poppins ExtraBold Italic, uppercase   // two-line question hook in the black bar (stack layout) or on the facecam top (stackfull)
};

const FPS = 60, W = 1080;
// layouts: "stack" (user 2026-12-08: the KreekCraft layout, 1080x1920: black hook bar, facecam above gameplay) and
// "split34" (the friend's reference as delivered, 1080x1440, no hook bar)
export const LAYOUTS = {
  stack: {H: 1920, BAR: 200, TOPH: 700, DIV: 6},
  split34: {H: 1440, BAR: 0, TOPH: 715, DIV: 10},
  // user 2026-12-12 (Jynxzi): the stack layout in full 9:16, no black bar; the hook sits on the top of the facecam
  stackfull: {H: 1920, BAR: 0, TOPH: 860, DIV: 6},
  // user 2026-12-13 (Jynxzi "with a bar", reference 4): black hook bar ~14 %, facecam, gameplay; italic caps hook with an emoji pair
  stackbar: {H: 1920, BAR: 270, TOPH: 700, DIV: 6},
};
const c01 = (x: number) => Math.max(0, Math.min(1, x));
const quintOut = (x: number) => 1 - Math.pow(1 - x, 5);
const quintInOut = (x: number) => (x < 0.5 ? 16 * x ** 5 : 1 - Math.pow(-2 * x + 2, 5) / 2);
const cubicOut = (x: number) => 1 - Math.pow(1 - c01(x), 3);

const camAt = (K: Cam[], s: number) => {
  let cx = K[0][1], cy = K[0][2], z = K[0][3], last = K[0][0];
  for (let i = 1; i < K.length; i++) {
    const [t, x, y, zz, mode] = K[i]; if (s < t) break;
    if (mode === 'cut') { cx = x; cy = y; z = zz; last = t; continue; }
    const d = mode === 'punch' ? 0.22 : 0.55;
    const k = mode === 'punch' ? quintOut(c01((s - t) / d)) : quintInOut(c01((s - t) / d));
    cx = cx + (x - cx) * k; cy = cy + (y - cy) * k; z = z + (zz - z) * k; last = t + d;
  }
  return {cx, cy, z: z * (1 + Math.min(0.03, Math.max(0, s - last) * 0.01))};
};
/** source rect centred on (cx, cy) that covers a pw x ph panel at zoom z (z 1 = the source height fills the panel) */
const fit = (sw: number, sh: number, pw: number, ph: number, cx: number, cy: number, sc: number) => {
  const hw = pw / 2 / sc, hh = ph / 2 / sc;
  const x = Math.min(Math.max(cx, hw), sw - hw), y = Math.min(Math.max(cy, hh), sh - hh);
  return {sc, tx: pw / 2 - x * sc, ty: ph / 2 - y * sc};
};

const Panel: React.FC<{src: string; sw: number; sh: number; pw: number; ph: number; top: number; T: {sc: number; tx: number; ty: number};
  blur?: number; zs?: number; filter?: string; still?: string}> = ({src, sw, sh, pw, ph, top, T, blur = 0, zs = 1, filter, still}) =>
  <div style={{position: 'absolute', left: 0, top, width: pw, height: ph, overflow: 'hidden'}}>
    <AbsoluteFill style={{transform: `scale(${zs})`, filter: [blur > 0.5 ? `blur(${blur.toFixed(1)}px)` : '', filter ?? ''].join(' ').trim() || undefined}}>
      {still
        ? <Img src={staticFile(still)} style={{position: 'absolute', left: 0, top: 0, width: sw, height: sh, transformOrigin: '0 0', transform: `translate(${T.tx}px, ${T.ty}px) scale(${T.sc})`}} />
        : <OffthreadVideo src={src} muted style={{position: 'absolute', left: 0, top: 0, width: sw, height: sh, transformOrigin: '0 0', transform: `translate(${T.tx}px, ${T.ty}px) scale(${T.sc})`}} />}
    </AbsoluteFill>
  </div>;

export const SplitClip: React.FC<{clip: string}> = ({clip}) => {
  const P = SPLITS[clip];
  const L = LAYOUTS[P.layout ?? 'stack'];
  const H = L.H, BAR = L.BAR, TOPH = L.TOPH, BOTY = BAR + TOPH + L.DIV, BOTH = H - BOTY, FULLH = H - BAR;
  const ok = useFonts();
  const s = useCurrentFrame() / FPS;
  const src = staticFile(`byb3/${P.name}_src.mp4`);
  const [SW, SH] = P.src_wh;
  const [fx, fy, fw, fh] = P.face;
  const full = (P.full ?? []).find(([a, b]) => s >= a && s < b);
  const bw = (P.bw ?? []).find(([a, b]) => s >= a && s < b);
  let zs = 1, zb = 0;   // zoom-blur on cuts (same as BarClip)
  P.cuts.forEach((tc) => { const k = 1 - Math.abs(s - tc) / 0.12; if (k > 0) { zs = 1 + 0.16 * k * k; zb = 16 * k * k; } });
  // facecam: fills the top panel with a slow drift; in a "full" beat it fills the frame, tight, pushing in
  const fsc = full ? Math.max(W / (fw * 0.62), FULLH / (fh * 0.9)) * (1 + 0.1 * cubicOut((s - full[0]) / (full[1] - full[0]))) : 1;
  const inBox = (v: number, a: number, len: number, half: number) => Math.min(Math.max(v, a + half), a + len - half);   // keep the full-frame face crop inside the facecam box
  const faceT = full
    ? fit(SW, SH, W, FULLH, inBox(full[2] ?? fx + fw * 0.5, fx, fw, W / 2 / fsc), inBox(full[3] ?? fy + fh * 0.47, fy, fh, FULLH / 2 / fsc), fsc)
    : fit(SW, SH, W, TOPH, fx + fw / 2, fy + fh / 2, Math.max(W / fw, TOPH / fh) * (1.02 + 0.004 * s));
  const c = camAt(P.cam, bw ? bw[0] : s);
  // the gameplay window never shows the streamer's own facecam overlay (box on the left edge): zoom in enough and stay right of it
  const gx0 = fx === 0 ? fx + fw : 0;
  const gsc = Math.max((BOTH / SH) * c.z * (bw ? 1 + 0.08 * cubicOut((s - bw[0]) / (bw[1] - bw[0])) : 1), W / (SW - gx0));
  const gameT = fit(SW, SH, W, BOTH, Math.max(c.cx, gx0 + W / 2 / gsc), c.cy, gsc);
  const fl = (P.flash ?? []).find(([t]) => s >= t && s < t + 0.3);
  const flA = fl ? 0.7 * (1 - c01((s - fl[0]) / 0.3)) : 0;
  const hb = (P.hearts ?? []).find(([a, b]) => s >= a && s < b);
  const fadeA = c01((s - (P.dur - (P.fade ?? 0.5))) / (P.fade ?? 0.5));
  const mg = P.music_gain ?? 0.05;
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    {full
      ? <Panel src={src} sw={SW} sh={SH} pw={W} ph={FULLH} top={BAR} T={faceT} blur={zb} zs={zs} />
      : <>
        <Panel src={src} sw={SW} sh={SH} pw={W} ph={TOPH} top={BAR} T={faceT} blur={zb} zs={zs} />
        <Panel src={src} sw={SW} sh={SH} pw={W} ph={BOTH} top={BOTY} T={gameT} blur={zb} zs={zs}
          still={bw ? bw[2] : undefined} filter={bw ? 'grayscale(1) contrast(1.18) brightness(1.04)' : undefined} />
        <div style={{position: 'absolute', left: 0, top: BAR + TOPH, width: W, height: L.DIV, background: 'rgba(255,255,255,0.4)'}} />
      </>}
    {flA > 0 && fl && <div style={{position: 'absolute', left: 0, top: BAR, width: W, height: H - BAR, background: fl[1], mixBlendMode: 'multiply', opacity: flA}} />}
    {/* hook: static two centred white lines in the black bar, Apple emoji at the end (same as BarClip) */}
    {ok && (BAR > 0 || P.layout === 'stackfull') && P.hook && (() => {
      const caps = P.hook_style === 'caps', em = P.emoji ? (Array.isArray(P.emoji) ? P.emoji : [P.emoji]) : [];
      const lines = caps ? P.hook.map((l) => l.toUpperCase()) : P.hook;
      const cw = caps ? 0.66 : 0.62, cap = caps ? 58 : 52;
      return <div style={{position: 'absolute', left: 30, right: 30, bottom: BAR > 0 ? H - BAR + (caps ? 22 : 26) : H - 270, textAlign: 'center', color: '#fff',
        fontFamily: caps ? 'Poppins' : 'Montserrat', fontWeight: 800, fontStyle: caps ? 'italic' : 'normal', lineHeight: 1.1, whiteSpace: 'nowrap',
        textShadow: BAR > 0 ? undefined : '0 3px 10px rgba(0,0,0,.9), 0 0 3px rgba(0,0,0,.9)',
        fontSize: Math.min(cap, Math.floor(1020 / (cw * Math.max(...lines.map((l, i) => l.length + (i === lines.length - 1 ? 1.9 * em.length : 0))))))}}>
        {lines.map((l, i) => <div key={i}>{l}{i === lines.length - 1 && em.map((e, k) =>
          <Img key={k} src={staticFile(`emoji-ios/${e}.png`)} style={{height: '1em', marginLeft: k ? 2 : 8, verticalAlign: '-0.14em'}} />)}</div>)}
      </div>; })()}
    {hb && <div style={{position: 'absolute', top: BAR + 34, left: 0, width: W, display: 'flex', justifyContent: 'center', gap: 6}}>
      {[...Array(hb[2])].map((_, i) => { const red = hb[2] - Math.floor(((s - hb[0]) / (hb[1] - hb[0])) * (hb[2] + 0.999));
        return <Img key={i} src={staticFile(`emoji-ios/${i < red ? '2764' : '1f5a4'}.png`)} style={{width: 52, height: 52}} />; })}
    </div>}
    {(P.emo ?? []).map(([t0, t1, code, x, y, w], i) => s >= t0 && s < t1 &&
      <Img key={'e' + i} src={staticFile(`emoji-ios/${code}.png`)} style={{position: 'absolute', left: x - w / 2, top: y, width: w,
        opacity: c01((s - t0) / 0.12) * c01((t1 - s) / 0.15), transform: `scale(${0.7 + 0.3 * cubicOut((s - t0) / 0.18)}) translateY(${(4 * Math.sin((s - t0) * 2.4)).toFixed(2)}px)`}} />)}
    {ok && P.dz.map(([t0, t1, txt, st, acc, y, b0, b1], i) => s >= t0 && s < t1 &&
      <DzText key={'dz' + i} id={`s${i}`} text={txt} style={st} accent={acc ?? undefined} t={s - (b0 ?? t0)} dur={(b1 ?? t1) - (b0 ?? t0)} y={y} />)}
    {fadeA > 0 && <div style={{position: 'absolute', left: 0, top: BAR, width: W, height: H - BAR, background: '#000', opacity: fadeA}} />}
    <OffthreadVideo src={src} style={{display: 'none'}} />
    {P.music && <Audio src={staticFile(`tl/music/${P.music}.wav`)} volume={(fr) => mg * Math.min(1, fr / FPS / 0.4, (P.dur - fr / FPS) / 0.6)} loop />}
    {[...P.cuts.map((t): [number, string, number, number?] => [t - 0.1, 'res/swoosh.mp3', P.cut_sfx ?? 0.15]), ...((P.sfx ?? []) as [number, string, number, number?][])].filter(([t]) => t >= 0)
      .map(([t, n, v, len], i) => <Sequence key={i} from={Math.round(t * FPS)} durationInFrames={len ? Math.round(len * FPS) : undefined}>
        <Audio src={staticFile(n)} volume={(fr) => len ? v * Math.min(1, (len * FPS - fr) / 12) : v} /></Sequence>)}
  </AbsoluteFill>;
};
export const seamOf = (layout: keyof typeof LAYOUTS = 'stack') => { const L = LAYOUTS[layout]; return L.BAR + L.TOPH + L.DIV / 2; };
