// Podcast clip, full 9:16, in the look of the Aspire reference the user sent (2026-12-04: "make it like that, high quality, looks like it
// was made using after effects"). Reference look: 9:16 crops of the 4K multi-cam episode that cut with the speaker, a two-line caps title
// at the top with coloured key words, the ASPIRE logo top right, heavy rounded caps captions low in the frame that BUILD word by word
// with coloured + glowing key words, an italic yellow "*context*" note above them, and a one-beat colour flash on the big lines.
// AE layer on top (same camera as AEClip): eased reframes and punch-ins with real sub-frame motion blur, slow creep while holding,
// pop-in words (scale overshoot + blur on one curve), zoom-blur cuts, light grain + vignette. No AI voice (brief), music well under.
// Props: src/byb/ae/<name>.json from kreek/prep_ae.py + the cfg "ae" block.
import {loadFont} from '@remotion/fonts';
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';

loadFont({family: 'Montserrat', url: staticFile('Montserrat-Black.woff2'), weight: '800'});

type Cam = [number, number, number, number, 'cut' | 'ease' | 'punch'];   // [t, source cx, cy, zoom (1 = cover), move]
type W = {t: string; a: number; b: number};
type Col = 'w' | 'y' | 'r' | 'g' | 'c' | 'p';
export type Pod = {
  name: string; dur: number; src_wh: [number, number]; cuts: number[]; words: W[];
  cam: Cam[];
  title: [string, Col][][];                 // lines of [text, colour]
  colors: Record<string, Col>;              // caption word (normalised) -> colour
  notes?: [number, number, string][];       // [t0, t1, "*16 YEARS OLD*"]
  flash?: [number, Col][];                  // one-beat colour wash
  breaks?: number[];                        // force a new caption group at these times
  logo?: string;                            // brand logo png (public path), top right
  brand?: [string, string];                 // text wordmark when there is no logo file: [main, accent], e.g. ['@BACKYARD', 'BREAKS']
  music?: string; music_gain?: number; sfx?: [number, string, number][];   // music optional: trailers carry their own score
  cta?: [string, string];                   // persistent on-screen CTA pill under the footage: [text, accent colour css]
  wide_h?: number;                          // wide panel height (default the source's own aspect at full width); taller crops the sides
  wide?: boolean;                           // 16:9 trailer footage: full-width panel over a blurred copy of itself (keeps title cards whole)
};
import pod_a from './ae/pod_a.json';
import pod_b from './ae/pod_b.json';
import pod_c from './ae/pod_c.json';
import pod_d from './ae/pod_d.json';
import tl_tt from './ae/tl_tt.json';
import tl_pb from './ae/tl_pb.json';
import mar_bishop from './ae/mar_bishop.json';
import mar_exped from './ae/mar_exped.json';
import mar_symb from './ae/mar_symb.json';
import mar2_bishop from './ae/mar2_bishop.json';
import mar2_exped from './ae/mar2_exped.json';
import mar2_symb from './ae/mar2_symb.json';
import pd_champ from './ae/pd_champ.json';
import pd_father from './ae/pd_father.json';
export const PODS: Record<string, Pod> = {pod_a, pod_b, pod_c, pod_d, tl_tt, tl_pb, mar_bishop, mar_exped, mar_symb, mar2_bishop, mar2_exped, mar2_symb, pd_champ, pd_father} as unknown as Record<string, Pod>;

const FPS = 60, WD = 1080, HT = 1920;
const COL: Record<Col, string> = {w: '#FFFFFF', y: '#FFE14A', r: '#FF3B3B', g: '#43F06B', c: '#3FE0FF', p: '#FF5BD8'};
const c01 = (x: number) => Math.max(0, Math.min(1, x));
const quintOut = (x: number) => 1 - Math.pow(1 - x, 5);
const quintInOut = (x: number) => (x < 0.5 ? 16 * x ** 5 : 1 - Math.pow(-2 * x + 2, 5) / 2);
const backOut = (x: number) => { const k = 1.9; return 1 + (k + 1) * Math.pow(x - 1, 3) + k * Math.pow(x - 1, 2); };
const norm = (t: string) => t.replace(/[^A-Za-z0-9$%]/g, '').toUpperCase();

const camAt = (P: Pod, s: number) => {
  const K = P.cam; let cx = K[0][1], cy = K[0][2], z = K[0][3], last = K[0][0];
  for (let i = 1; i < K.length; i++) {
    const [t, x, y, zz, mode] = K[i]; if (s < t) break;
    if (mode === 'cut') { cx = x; cy = y; z = zz; last = t; continue; }
    const d = mode === 'punch' ? 0.28 : 0.6;
    const k = mode === 'punch' ? quintOut(c01((s - t) / d)) : quintInOut(c01((s - t) / d));
    cx = cx + (x - cx) * k; cy = cy + (y - cy) * k; z = z + (zz - z) * k; last = t + d;
  }
  return {cx, cy, z: z * (1 + Math.min(0.025, Math.max(0, s - last) * 0.008))};
};
const xf = (P: Pod, c: {cx: number; cy: number; z: number}) => {
  const [SW, SH] = P.src_wh; const sc = Math.max(WD / SW, HT / SH) * Math.max(1, c.z);
  const hw = WD / 2 / sc, hh = HT / 2 / sc;
  const cx = Math.min(Math.max(c.cx, hw), SW - hw), cy = Math.min(Math.max(c.cy, hh), SH - hh);
  return {sc, tx: WD / 2 - cx * sc, ty: HT / 2 - cy * sc};
};
/** wide layout: the panel is 1080 x (1080·SH/SW) at WIDE_TOP; zoom 1 = the whole frame across the panel's width */
const WIDE_TOP = 640;
const xfw = (P: Pod, c: {cx: number; cy: number; z: number}) => {
  const [SW, SH] = P.src_wh; const PH = P.wide_h ?? WD * SH / SW; const sc = Math.max(WD / SW, PH / SH) * Math.max(1, c.z);
  const hw = WD / 2 / sc, hh = PH / 2 / sc;
  const cx = Math.min(Math.max(c.cx, hw), SW - hw), cy = Math.min(Math.max(c.cy, hh), SH - hh);
  return {sc, tx: WD / 2 - cx * sc, ty: PH / 2 - cy * sc};
};
const tglow = (c: Col) => `0 4px 0 rgba(0,0,0,.9), 0 0 3px rgba(0,0,0,.95), 0 6px 14px rgba(0,0,0,.6)${c === 'w' ? '' : `, 0 0 10px ${COL[c]}55`}`;
const glow = (c: Col) => c === 'w' ? '0 5px 0 rgba(0,0,0,.55), 0 6px 18px rgba(0,0,0,.7)' : `0 5px 0 rgba(0,0,0,.55), 0 0 18px ${COL[c]}AA, 0 0 36px ${COL[c]}55`;

export const PodClip: React.FC<{clip: string}> = ({clip}) => {
  const P = PODS[clip];
  const f = useCurrentFrame(), s = f / FPS;
  const src = staticFile(`byb3/${P.name}_src.mp4`);
  // camera + motion blur
  const T0 = (P.wide ? xfw : xf)(P, camAt(P, s)), Tp = (P.wide ? xfw : xf)(P, camAt(P, s - 0.5 / FPS));
  const disp = Math.abs(Tp.tx - T0.tx) + Math.abs(Tp.ty - T0.ty) + Math.abs(Tp.sc - T0.sc) * 900;
  const nS = P.cam.some((k) => k[4] === 'cut' && Math.abs(s - k[0]) < 1.5 / FPS) ? 0 : Math.min(8, Math.floor(disp / 3));
  const samples = [T0]; for (let i = 1; i <= nS; i++) samples.push((P.wide ? xfw : xf)(P, camAt(P, s - (0.5 / FPS) * (i / nS))));
  // zoom-blur on source cuts
  let trS = 1, trB = 0;
  P.cuts.forEach((tc) => { const k = 1 - Math.abs(s - tc) / 0.12; if (k > 0) { trS = 1 + 0.16 * k * k; trB = 16 * k * k; } });
  // colour wash flash
  const fl = (P.flash ?? []).find(([t]) => s >= t && s < t + 0.3);
  const flA = fl ? 0.75 * (1 - c01((s - fl[0]) / 0.3)) : 0;
  // caption groups: build word by word, new group at punctuation / 5 words / pauses / forced breaks
  const groups: W[][] = []; let cur: W[] = [];
  const WS = P.words.filter((w) => w.t.trim());
  WS.forEach((w, i) => { cur.push(w); const nx = WS[i + 1];
    if (/[.!?]$/.test(w.t) || cur.length >= 5 || !nx || nx.a - w.b > 0.45 || (P.breaks ?? []).some((b) => w.b <= b && nx.a >= b - 0.01)) { groups.push(cur); cur = []; } });
  const gi = groups.findIndex((g, i) => s >= g[0].a - 0.03 && (i === groups.length - 1 || s < groups[i + 1][0].a - 0.03));
  const group = gi >= 0 && s <= groups[gi][groups[gi].length - 1].b + 0.4 ? groups[gi] : null;
  const note = (P.notes ?? []).find(([a, b]) => s >= a && s < b);
  const mg = P.music_gain ?? 0.08;
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden', fontFamily: 'Montserrat'}}>
    <svg width="0" height="0" style={{position: 'absolute'}}><defs>
      <filter id="pgrain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={Math.floor(f / 2) % 9} /><feColorMatrix type="saturate" values="0" /></filter>
    </defs></svg>
    {P.wide && <AbsoluteFill style={{opacity: 0.9}}>
      <OffthreadVideo src={src} muted style={{position: 'absolute', left: (WD - HT * P.src_wh[0] / P.src_wh[1]) / 2, top: 0, width: HT * P.src_wh[0] / P.src_wh[1], height: HT,
        filter: 'blur(42px) brightness(0.38) saturate(1.3)'}} />
    </AbsoluteFill>}
    <div style={P.wide ? {position: 'absolute', left: 0, top: P.wide_h ? 1370 - P.wide_h : WIDE_TOP, width: WD, height: P.wide_h ?? WD * P.src_wh[1] / P.src_wh[0], overflow: 'hidden',
      boxShadow: '0 0 70px rgba(0,0,0,.75)', transform: `scale(${trS})`, filter: trB > 0.5 ? `blur(${trB.toFixed(1)}px)` : undefined}
      : {position: 'absolute', inset: 0, transform: `scale(${trS})`, filter: trB > 0.5 ? `blur(${trB.toFixed(1)}px)` : undefined}}>
      {samples.map((T, i) => <AbsoluteFill key={i} style={{opacity: 1 / (i + 1)}}>
        <OffthreadVideo src={src} muted style={{position: 'absolute', left: 0, top: 0, width: P.src_wh[0], height: P.src_wh[1], transformOrigin: '0 0',
          transform: `translate(${T.tx}px, ${T.ty}px) scale(${T.sc})`, filter: 'contrast(1.06) saturate(1.08)'}} />
      </AbsoluteFill>)}
      {flA > 0 && fl && P.wide && <AbsoluteFill style={{background: COL[fl[1]], mixBlendMode: 'color', opacity: flA}} />}
    </div>
    {flA > 0 && fl && !P.wide && <AbsoluteFill style={{background: COL[fl[1]], mixBlendMode: 'color', opacity: flA}} />}
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 58%, rgba(0,0,0,0.38) 100%)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 62%, rgba(0,0,0,0.35) 100%)'}} />
    <AbsoluteFill style={{opacity: 0.05, mixBlendMode: 'overlay'}}><svg width={WD} height={HT}><rect width={WD} height={HT} filter="url(#pgrain)" /></svg></AbsoluteFill>
    {/* logo (brief: clearly visible, every clip) */}
    {P.logo && <Img src={staticFile(P.logo)} style={{position: 'absolute', top: 52, right: 44, width: 250, filter: 'drop-shadow(0 2px 6px rgba(0,0,0,.35))'}} />}
    {P.brand && <div style={{position: 'absolute', top: 54, right: 44, fontSize: 30, fontWeight: 800, letterSpacing: '0.06em', color: '#fff', textShadow: '0 2px 8px rgba(0,0,0,.55)', opacity: 0.92}}>
      {P.brand[0]}<span style={{color: COL.y}}>{P.brand[1]}</span></div>}
    {/* title: two caps lines, coloured key words, slides in once */}
    <div style={{position: 'absolute', top: 205, left: 40, right: 40, textAlign: 'center', lineHeight: 1.06}}>
      {P.title.map((line, li) => <div key={li} style={{fontSize: 60, fontWeight: 800, letterSpacing: '0.01em',
        opacity: quintOut(c01((s - li * 0.08) / 0.35)), transform: `translateY(${(1 - quintOut(c01((s - li * 0.08) / 0.4))) * 26}px)`,
        filter: s - li * 0.08 < 0.3 ? `blur(${(1 - c01((s - li * 0.08) / 0.3)) * 10}px)` : undefined}}>
        {line.map(([t, c], i) => <span key={i} style={{color: COL[c], textShadow: tglow(c)}}>{t}{i < line.length - 1 ? ' ' : ''}</span>)}</div>)}
    </div>
    {/* context note */}
    {note && <div style={{position: 'absolute', top: 1318, left: 40, right: 40, textAlign: 'center', fontSize: 46, fontWeight: 800, fontStyle: 'italic', color: COL.y,
      textShadow: glow('y'), opacity: quintOut(c01((s - note[0]) / 0.2)), transform: `translateY(${(1 - quintOut(c01((s - note[0]) / 0.25))) * 14}px)`}}>{note[2]}</div>}
    {/* captions: words pop in as spoken (scale overshoot + blur), coloured + glowing key words */}
    {group && <div style={{position: 'absolute', top: 1400, left: 70, right: 70, textAlign: 'center', fontSize: 74, fontWeight: 800, lineHeight: 1.08, textTransform: 'uppercase'}}>
      {group.map((w, i) => { const k = c01((s - w.a + 0.02) / (9 / FPS)); if (s < w.a - 0.02) return null;
        const c = P.colors[norm(w.t)] ?? 'w';
        return <span key={i} style={{display: 'inline-block', marginRight: '0.24em', color: COL[c], textShadow: glow(c), transform: `scale(${0.6 + 0.4 * backOut(k)})`,
          filter: k < 1 ? `blur(${((1 - k) * 6).toFixed(1)}px)` : undefined}}>{w.t}</span>; })}
    </div>}
    {/* persistent CTA (e.g. the brief's required "GET POPDARTS FOR CHRISTMAS"): readable, below the action, gentle pulse */}
    {P.cta && <div style={{position: 'absolute', left: 0, width: WD, top: 1600, display: 'flex', justifyContent: 'center',
      opacity: quintOut(c01((s - 0.15) / 0.35)), transform: `scale(${1 + 0.025 * Math.sin(s * 3.2)})`}}>
      <div style={{background: P.cta[1], color: '#fff', fontSize: 50, fontWeight: 800, padding: '18px 40px', borderRadius: 60, letterSpacing: '0.02em',
        border: '5px solid #fff', boxShadow: `0 10px 34px rgba(0,0,0,.55), 0 0 30px ${P.cta[1]}88`, textShadow: '0 3px 0 rgba(0,0,0,.35)'}}>{P.cta[0]}</div></div>}
    {/* audio: the real conversation, music well under it */}
    <OffthreadVideo src={src} style={{display: 'none'}} />
    {P.music && <Audio src={staticFile(`tl/music/${P.music}.wav`)} volume={(fr) => mg * Math.min(1, fr / FPS / 0.4, (P.dur - fr / FPS) / 0.6)} loop />}
    {[...P.cuts.map((t): [number, string, number] => [t - 0.1, 'res/swoosh.mp3', 0.22]), ...(P.sfx ?? [])].filter(([t]) => t >= 0)
      .map(([t, n, v], i) => <Sequence key={i} from={Math.round(t * FPS)}><Audio src={staticFile(n)} volume={v} /></Sequence>)}
  </AbsoluteFill>;
};
