// "What If You Shrank in HALF Every Night?", opening 37 s (look test). Script: stick/001-half/SCRIPT.md. Cuts are keyed to the voice lines.
import React from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import vo from './half_open.json';
import {cl, ease, INK, lerp, Pip, pop, seg, walk} from './rig';
import {Ant, Cloche, Defs, FloorWorld, Kitchen} from './sets';
export const HALF_OPEN_S = vo.dur;
if (typeof document !== 'undefined') { const h = delayRender('fonts'); Promise.all([['Guy', 'fonts/luckiestguy/LuckiestGuy-Regular.ttf'], ['Marker', 'fonts/permanent-marker-400-normal.woff2']].map(([n, f]) => new FontFace(n, `url(${staticFile(f)})`).load().then((x) => document.fonts.add(x)))).then(() => continueRender(h)); }
const L = vo.lines, A = (i: number) => L[i].a;
export const T: React.FC<{x: number; y: number; size: number; k?: number; r?: number; c?: string; o?: string; a?: 'start' | 'middle' | 'end'; children: React.ReactNode}> = ({x, y, size, k = 1, r = 0, c = '#fff3da', o = INK, a = 'middle', children}) =>
  k <= 0 ? null : <g transform={`translate(${x},${y}) rotate(${r}) scale(${k})`} fontFamily="Guy" fontSize={size} textAnchor={a} strokeLinejoin="round"><text y={size * 0.07} fill={INK} stroke={INK} strokeWidth={size * 0.24} opacity={0.55}>{children}</text><text fill={c} stroke={o} strokeWidth={size * 0.17} paintOrder="stroke">{children}</text></g>;
/** measured label: a thin line from a dot on the object to plain text */
export const Tag: React.FC<{x: number; y: number; tx: number; ty: number; k: number; size?: number; children: React.ReactNode; a?: 'start' | 'end'; c?: string}> = ({x, y, tx, ty, k, size = 46, children, a = 'start', c}) => k <= 0 ? null : <g>
  <path d={`M${x},${y}L${lerp(x, tx, cl(k))},${lerp(y, ty, cl(k))}`} stroke={INK} strokeWidth={11} strokeLinecap="round" /><path d={`M${x},${y}L${lerp(x, tx, cl(k))},${lerp(y, ty, cl(k))}`} stroke="#fff3da" strokeWidth={5} strokeLinecap="round" /><circle cx={x} cy={y} r={10} fill="#ff5a4a" stroke="#fff3da" strokeWidth={4} />
  <T x={tx + (a === 'start' ? 16 : -16)} y={ty + size * 0.34} size={size} k={k} a={a} c={c}>{children}</T></g>;
export const Cam: React.FC<{x: number; y: number; z: number; r?: number; children: React.ReactNode}> = ({x, y, z, r = 0, children}) => <g transform={`translate(960,540) rotate(${r}) scale(${z}) translate(${-x},${-y})`}>{children}</g>;
export const Motes: React.FC<{t: number}> = ({t}) => <g>{Array.from({length: 34}, (_, i) => { const q = (i * 0.618) % 1, x = (q * 2100 + Math.sin(t * 0.4 + i) * 40) % 1960, y = 1080 - ((i * 137 + t * (12 + (i % 5) * 6)) % 1120); return <circle key={i} cx={x} cy={y} r={1.5 + (i % 4) * 0.8} fill="#ffe9b8" opacity={0.18 + 0.25 * Math.abs(Math.sin(t + i))} />; })}</g>;
export const Flash: React.FC<{t: number; at: number; c?: string}> = ({t, at, c = '#fff7dc'}) => { const k = 1 - (t - at) / 0.22; return t < at || k <= 0 ? null : <rect width={1920} height={1080} fill={c} opacity={k * 0.75} />; };
export const Puff: React.FC<{x: number; y: number; t: number; at: number; s?: number}> = ({x, y, t, at, s = 1}) => { const k = (t - at) / 0.55; return k < 0 || k > 1 ? null : <g>{Array.from({length: 11}, (_, i) => { const q = i * 0.571, d = (60 + 190 * ease(k)) * s; return <circle key={i} cx={x + Math.cos(q) * d} cy={y + Math.sin(q) * d * 0.8} r={46 * s * (1 - k)} fill={i % 2 ? '#fff3da' : '#8ff0df'} stroke={INK} strokeWidth={5 * s * (1 - k)} />; })}</g>; };
const STEPS = [12, 24, 48, 96, 192, 384, 768, 1536, 3072, 6144, 12288];
// shot starts, seconds
const S = [0, A(2) - 0.1, A(4) - 0.1, A(5) - 0.1, A(7) - 0.08, A(8) - 0.12, A(9) - 0.08, A(10) - 0.1, A(12) - 0.1, A(15) - 0.12, vo.dur + 1];
const Shot: React.FC<{t: number}> = ({t}) => {
  const i = S.findIndex((a, n) => t >= a && t < (S[n + 1] ?? 1e9)), u = t - S[i], d = S[i + 1] - S[i], k = cl(u / d);
  if (i === 0) { const W: [string, number][] = [['WHAT IF YOU SHRANK', 0.3], ['IN HALF', 1.15], ['EVERY NIGHT?', 2.1]];
    return <><Cam x={lerp(1080, 1120, ease(k))} y={lerp(560, 575, k)} z={lerp(0.98, 1.05, ease(k))}><Kitchen t={t} /><Pip id="a" t={t} x={1590} y={1030} s={1.36} turn={-0.55} face={{mouth: t > 2.1 ? 'worry' : 'chew', look: [-3, 0], brow: t > 2.1 ? -0.7 : 0, lift: t > 2.1 ? 8 : 0, eye: t > 2.1 ? 1.12 : 1}} pizza aR={[106, -214 + Math.sin(t * 5) * 5]} aL={[-58, -122]} head={Math.sin(t * 1.7) * 3} /></Cam>
      <T x={860} y={250} size={104} k={pop(t, W[0][1])} r={-3}>{W[0][0]}</T><T x={860} y={440} size={196} k={pop(t, W[1][1])} r={-3} c="#ffd23f" o="#c42a3a">{W[1][0]}</T><T x={860} y={570} size={112} k={pop(t, W[2][1])} r={-3}>{W[2][0]}</T></>; }
  if (i === 1) { const p = A(3) + 0.05, sm = t >= p, s = sm ? lerp(1.42, 0.71, pop(t, p, 0.28)) : 1.42;
    return <><Cam x={lerp(880, 900, k)} y={sm ? lerp(680, 740, seg(t, p, p + 1.2)) : 680} z={sm ? lerp(1.32, 1.5, seg(t, p, p + 1.2)) : lerp(1.28, 1.32, k * 2)}><Kitchen t={t} />
      <path d="M690,1010H1210M690,425H1210" stroke="#fff3da" strokeWidth={5} strokeDasharray="16 14" opacity={0.75} />{sm && <path d="M690,717H1210" stroke="#8ff0df" strokeWidth={6} strokeDasharray="16 14" />}
      <Pip id="b" t={t} x={890} y={1010} s={s} squash={sm ? Math.sin((t - p) * 26) * 0.5 * Math.exp(-(t - p) * 7) : 0} aL={sm ? [-84, -262] : [-64, -118]} aR={sm ? [84, -262] : [106, -206]} pizza={!sm} face={sm ? {mouth: 'o', eye: 1.2, lift: 12, look: [0, 2]} : {mouth: 'smirk', look: [2, 0]}} turn={sm ? 0 : 0.3} />
      <Puff x={890} y={800} t={t} at={p} /><Tag x={1010} y={sm ? 717 : 425} tx={1120} ty={sm ? 660 : 545} k={sm ? pop(t, p + 0.3) : pop(t, A(2) + 0.35)} size={62} c={sm ? '#8ff0df' : undefined}>{sm ? '2 FT 10' : '5 FT 8'}</Tag></Cam>
      <T x={1560} y={150} size={120} k={pop(t, sm ? p : S[1] + 0.1)} r={-4} c={sm ? '#8ff0df' : '#ffd23f'}>{sm ? 'TOMORROW' : 'TONIGHT'}</T><Flash t={t} at={p} /></>; }
  if (i === 2) { const dip = seg(t, A(4) + 1.6, A(4) + 2.4);
    return <Cam x={960 + (1 - ease(k)) * 40} y={lerp(560, 535, ease(k))} z={lerp(1.07, 1.15, ease(k))}><FloorWorld t={t} blur far={0.72} />
      <g transform="translate(1470,1015)"><path d="M-70,0Q-100,-70 -30,-96Q20,-140 74,-88Q120,-50 86,0Z" fill="#e0a860" stroke={INK} strokeWidth={7} /><path d="M-40,-56Q0,-96 50,-70" stroke="#ffe0a0" strokeWidth={9} fill="none" strokeLinecap="round" /></g>
      <Ant x={1190 - 40 * ease(k)} y={985} s={1.06} t={t} dip={dip} /><Pip id="c" t={t} x={440} y={1000} s={0.78} turn={0.75} head={-8 - dip * 4} lean={-3 - dip * 5} aL={[-70, -150]} aR={[74, -210 - dip * 40]} fR={[34, 0]} face={{mouth: dip > 0.3 ? 'worry' : 'o', eye: 1.22, lift: 12, look: [4, -4]}} />
      <Tag x={440} y={660} tx={330} ty={430} k={pop(t, A(4) + 0.5)} size={60} a="start" c="#ffd23f">YOU, NIGHT 10</Tag></Cam>; }
  if (i === 3) return <Cam x={960} y={540} z={lerp(1, 1.13, ease(k))}><g filter="url(#b6)"><Cam x={2010} y={470} z={2.1}><Kitchen t={t} /></Cam></g>
      <rect x={-100} y={850} width={2120} height={300} fill="url(#wood)" stroke={INK} strokeWidth={9} /><path d="M-100,874H2020M200,930Q600,910 980,934T1800,924M-50,1000Q500,980 900,1002T2000,990" stroke="#ffd79a" strokeWidth={7} opacity={0.4} fill="none" />
      <Cloche x={960} y={866} t={t} s={3.9} /><circle cx={960} cy={300} r={900} fill="url(#glow)" style={{mixBlendMode: 'screen'}} opacity={0.35} />
      <Tag x={1150} y={640} tx={1290} ty={500} k={pop(t, A(5) + 0.45)} size={96} c="#8ff0df">THE CURE</Tag></Cam>;
  if (i === 4) { const n = Math.min(12, Math.floor(seg(t, A(7), A(7) + 0.75) * 12.99));
    return <Cam x={lerp(1450, 1465, k)} y={600} z={lerp(1.0, 1.04, ease(k))}><Kitchen t={t} /><Pip id="e" t={t} x={720} y={1040} s={1.3} turn={0.7} pizza aR={[108, -212]} aL={[-56, -120]} face={{mouth: 'smirk', look: [4, 0]}} />
      {Array.from({length: 12}, (_, j) => j < n ? <g key={j} transform={`translate(${852 + j * 74},${1052 + (j % 2) * 26}) scale(${pop(t, A(7) + (j / 12) * 0.7, 0.2)})`}><ellipse cx={0} cy={0} rx={25} ry={11} fill="#fff3da" stroke={INK} strokeWidth={5} /></g> : null)}
      <T x={1290} y={930} size={150} k={pop(t, A(7) + 0.1)} c="#ffd23f" r={-2}>{n} STEPS</T></Cam>; }
  if (i === 5) { const y = seg(t, A(8) + 0.1, A(8) + 0.5) - seg(t, A(8) + 1.25, A(8) + 1.6);
    return <Cam x={960} y={540} z={lerp(1, 1.05, k)}><g filter="url(#b6)"><Cam x={1360} y={520} z={1.5}><Kitchen t={t} /></Cam></g><circle cx={1700} cy={200} r={700} fill="url(#glow)" style={{mixBlendMode: 'screen'}} opacity={0.5} />
      <Pip id="f" t={t} x={700} y={1560} s={2.75} turn={0.25} head={-4 - y * 7} pizza aR={[112, -205]} aL={y > 0.1 ? [-lerp(70, 34, y), -lerp(130, 292, y)] : [-70, -130]} face={{mouth: y > 0.35 ? 'yawn' : 'smirk', lid: lerp(0.42, 0.86, y), lift: y * 7}} />
      <T x={1400} y={430} size={150} k={pop(t, A(8) + 0.72)} r={-5} c="#ffd23f">TOMORROW</T></Cam>; }
  if (i === 6) return <><Cam x={960} y={540} z={lerp(1.12, 1.3, Math.pow(k, 0.5))} r={-2}><g filter="url(#b14)"><Cam x={1360} y={520} z={2}><Kitchen t={t} /></Cam></g><rect x={-200} y={-200} width={2400} height={1500} fill="#a3122e" opacity={0.55} style={{mixBlendMode: 'multiply'}} />
      <Pip id="g" t={t} x={960} y={2060} s={4.3} face={{mouth: 'worry', eye: 1.15, lift: 9, brow: -0.9, look: [Math.sin(t * 40) * 0.8, 0]}} /></Cam><T x={960} y={960} size={150} k={pop(t, A(9) + 0.25)} c="#ffe3da" o="#8d1030">THAT'S THE MISTAKE</T></>;
  if (i === 7) { const a0 = A(11) - 0.05, n = t < a0 ? 0 : Math.min(4, 1 + Math.floor((t - a0) / 0.52)), at = n ? a0 + (n - 1) * 0.52 : -9, sz = (q: number) => 1.3 / Math.pow(2, q), s = n ? lerp(sz(n - 1), sz(n), pop(t, at, 0.2)) : 1.3, cnt = 12 * Math.pow(2, n), w = 880 / cnt;
    const cam = seg(t, a0, a0 + 1.9);
    return <><Cam x={lerp(1450, 1400, cam)} y={lerp(610, 700, cam)} z={lerp(1, 1.1, cam)}><Kitchen t={t} /><Tag x={1950} y={600} tx={1790} ty={500} a="end" k={n ? 0 : pop(t, A(10) + 0.2)} size={60}>NEVER MOVES</Tag>
      {Array.from({length: cnt}, (_, j) => <ellipse key={j} cx={830 + (j + 0.5) * (880 / cnt)} cy={1052 + (j % 2) * w * 0.35} rx={w * 0.34} ry={w * 0.15} fill={n ? '#ff8a70' : '#fff3da'} stroke={INK} strokeWidth={Math.max(1.5, w * 0.06)} />)}
      <Pip id="i" t={t} x={720} y={1040} s={s} turn={0.6} aL={n ? [-84, -250] : [-60, -120]} aR={n ? [84, -250] : [66, -120]} face={{mouth: n ? 'worry' : 'flat', eye: n ? 1.2 : 1, lift: n ? 10 : 0, look: [4, 0]}} /><Puff x={720} y={1040 - 200 * s} t={t} at={at} s={Math.max(0.25, s)} />{n > 1 && <Tag x={720} y={1040 - 440 * s} tx={800} ty={860} k={1} size={64} c="#ffd23f">YOU</Tag>}</Cam>
      {n > 0 && <T x={960} y={300} size={190} k={lerp(0.8, 1, pop(t, at, 0.2))} c="#ff8a70" r={-2}>{`${Math.pow(2, n)}× THE STEPS`}</T>}</>; }
  if (i === 8) { const n = t < A(13) ? 0 : t < A(14) ? 1 : Math.min(10, 1 + Math.floor(seg(t, A(14), A(14) + 1.15) * 9.99)), f = [0.95, 0.8, 0.68, 0.58, 0.5, 0.43, 0.37, 0.32, 0.28, 0.25, 0.22][n], w = walk(t * 3.2, 28), at = t < A(13) ? A(12) : t < A(14) ? A(13) : A(14);
    return <Cam x={960} y={540 - 18 * ease(k)} z={lerp(1.0, 1.06, ease(k))}><FloorWorld t={t} far={f} /><Pip id="j" t={t} x={560} y={1010} s={0.92} back {...w} /><T x={1330} y={905} size={n > 6 ? 230 : 210} k={lerp(0.75, 1, pop(t, at, 0.25))} c={n > 6 ? '#ff8a70' : '#ffd23f'}>{STEPS[n].toLocaleString('en-US')}</T><T x={1330} y={990} size={70}>STEPS</T><T x={560} y={150} size={92} r={-3} k={1}>{`NIGHT ${n}`}</T></Cam>; }
  const dark = seg(t, vo.dur - 0.75, vo.dur - 0.45);
  return <><Cam x={lerp(620, 318, ease(k * 1.5))} y={lerp(560, 632, ease(k * 1.5))} z={lerp(1.05, 3.1, ease(k * 1.25))}><Kitchen t={t} /><Pip id="k" t={t} x={690} y={1030} s={1.3} turn={-0.7} pizza aR={[108, -212]} aL={[-60, -122]} face={{mouth: 'chew', look: [-4, 0]}} /></Cam><rect width={1920} height={1080} fill="#07031a" opacity={dark * 0.93} />
    <circle cx={960} cy={540} r={620} fill="url(#glow)" opacity={0.16 * (1 - dark)} style={{mixBlendMode: 'screen'}} /></>;
};
const Sfx: React.FC<{f: string; at: number; v?: number}> = ({f, at, v = 0.4}) => { const {fps} = useVideoConfig(); return <Sequence from={Math.max(0, Math.round(at * fps))} layout="none"><Audio src={staticFile(`sfx/${f}.mp3`)} volume={v} /></Sequence>; };
export const HalfOpen: React.FC = () => { const {fps} = useVideoConfig(), t = useCurrentFrame() / fps;
  return <AbsoluteFill style={{background: INK}}><svg viewBox="0 0 1920 1080" width="100%" height="100%"><Defs /><Shot t={t} /><Motes t={t} /><rect width={1920} height={1080} fill="url(#vig)" /></svg>
    <Audio src={staticFile('stick/half_open.wav')} /><Audio src={staticFile('music/Sneaky_Snitch.mp3')} volume={(f) => 0.1 * cl(f / 12) * cl((vo.dur * fps - f) / 20)} />
    {S.slice(1, -1).map((a, i) => <Sfx key={i} f="jorho-swish" at={a - 0.06} v={0.22} />)}
    {[0.3, 1.15, 2.1, A(2) + 0.35, A(5) + 0.45, A(8) + 0.72].map((a, i) => <Sfx key={'p' + i} f="jorho-pop" at={a} v={0.35} />)}
    <Sfx f="jorho-ting" at={A(3) + 0.05} v={0.4} /><Sfx f="ding" at={A(5) + 0.4} v={0.22} /><Sfx f="808-boom" at={A(9)} v={0.45} />{[0, 1, 2, 3].map((q) => <Sfx key={'h' + q} f="jorho-snap" at={A(11) - 0.05 + q * 0.52} v={0.4} />)}<Sfx f="808-boom" at={A(14) + 1.1} v={0.4} /><Sfx f="jorho-click" at={vo.dur - 0.72} v={0.6} /></AbsoluteFill>; };
