// Moving test of the realistic look (user 2026-12-23): opening of script 002, spider bite. Voice: stick/002-spider/test.txt. Backgrounds: stick/plates.sh.
import React, {useLayoutEffect, useRef} from 'react';
import * as THREE from 'three';
import {AbsoluteFill, Audio, cancelRender, continueRender, delayRender, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import vo from '../stick/spider_test.json';
import {Een, type EenP} from '../stick/een';
import {Spider} from '../stick/spider';
import {T} from '../stick/HalfOpen';
import {cl, ease, INK, lerp, pop, seg, walk} from '../stick/rig';
import {Traffic} from './traffic';
import {Card, type CardP, loadPlate, type Plate, type V} from './world';
const S = Math.sin, H = 92, L = vo.lines, F = (i: number, k: number) => lerp(L[i].a, L[i].b, k); export const SPIDER_TEST_S = vo.dur + 0.5; const JUMP = (L[12].w[2] as [string, number, number])[1] - 0.08;
/** camera move from the plate's own camera: o = metres right, up, forward; y, p, r = turn, tilt, roll (radians); z = zoom */
type Mv = {o?: V; y?: number; p?: number; r?: number; z?: number};
type Fr = {bg: string; mv: Mv; cards: CardP[]; haze?: number};
type C = {t: number; u: number; k: number; T: number};
const BOX: CardP['box'] = [-190, -490, 380, 510], SP: CardP['box'] = [-200, -240, 400, 260];
const een = (p: Partial<EenP> & {t: number}, at: Partial<CardP> & {p: V}): CardP => ({key: 'een', box: BOX, px: 3, h: 1.72, el: <Een id="e" x={0} y={0} cut {...p} />, ...at});
/** stuck to the bricks: dx, dz move him along the wall */
const onWall = (p: Partial<EenP> & {t: number}, dx = 0, dz = 0, roll = 0): CardP => een({back: true, peek: true, aL: [-138, -300], aR: [138, -290], fL: [-62, -6], fR: [66, 0], ...p}, {p: [0.35 + dx, -0.13, H - 1 + dz], n: [0, -1, 0], roll, sh: {o: [0.1, 0.1, -0.09], a: 0.55, b: 6}, tint: [1, 0.95, 0.88]});
const KT: V = [0.95, 0.88, 0.8];
const onFloor = (p: Partial<EenP> & {t: number}, x: number, y: number, z = 0): CardP => een(p, {p: [x, y, z], sh: {o: [0, 0.02, 0.012 - z], a: 0.42 * (1 - z), b: 9, flat: true}, tint: KT});
const behind = (p: Partial<EenP> & {t: number}, y = -0.8, h = 1.36, x = 2.1): CardP => een(p, {p: [x, y, 0], h, tint: KT});
const spider = (t: number, step: number, p: V, h = 0.145, roll = 0): CardP => ({key: 'sp', box: SP, px: 4, h, roll, p, el: <Spider x={0} y={0} t={t} step={step} />, tint: KT, sh: {o: [0, 0.004, 0.002], a: 0.5, b: 5, flat: true}});
const phone = (u: number, p: V): CardP => ({key: 'ph', box: [-40, -40, 80, 80], px: 3, h: 2.2, roll: u * 7, p, n: [-0.1, -0.45, 1], tint: [1, 0.95, 0.88], el: <g stroke={INK} strokeWidth={5}><rect x={-17} y={-30} width={34} height={60} rx={7} fill="#2c2b38" /><rect x={-11} y={-22} width={22} height={42} rx={2} fill="#ffa51f" strokeWidth={3} /></g>});
const TZ = 0.715, yell = {mouth: 'yell', eye: 1.15, lift: 7, brow: 1} as const;
/** [start, picture, entrance: whip left/right/up/down, punch, cut, sound] */
const SHOTS: [number, (c: C) => Fr, ('l' | 'r' | 'u' | 'd' | 'p' | 'c'), string?][] = [
  [0, ({u, T}) => ({bg: 'far', haze: 0.0011, mv: {o: [-4.4 * ease(u / 1.5), -1.2 * ease(u / 1.5), 8.5 * ease(u / 1.5)], y: 0.05 * ease(u / 1.5), p: 0.1 * ease(u / 1.5)}, cards: [onWall({t: T, head: S(T * 9) * 5, face: {...yell, look: [2, 6]}, fR: [66 + S(T * 17) * 8, 0]})]}), 'c', 'fast-whoosh'],
  [F(0, 0.58), ({u, T}) => ({bg: 'cling', haze: 0.0015, mv: {o: [0.15 * u, 0, 0.5 * ease(u / 1)], r: S(u * 5) * 0.02}, cards: [onWall({t: T, head: -8, aR: [138 - 40 * seg(u, 0.35, 0.5) + S(T * 30) * 5 * seg(u, 0.4, 0.5), -290 + 80 * seg(u, 0.35, 0.5)], face: {...yell, look: [3, 6]}}, 0, -0.05 * pop(u, 0.4, 0.2))]}), 'p', 'jorho-swish'],
  [L[1].a - 0.05, ({u, T}) => ({bg: 'down', haze: 0.0022, mv: {o: [0.35 * u, -0.5 * ease(u / 1), 0.4 * u], p: -0.07 * ease(u / 1), r: 0.05 * u}, cards: [onWall({t: T, head: 6, face: {mouth: 'o', eye: 1.25, lift: 8, look: [4, 6]}}), phone(u, [1.35 + u * 0.9, -0.6 - u * 0.2, H + 0.2 - 4.9 * u * u * 1.8])]}), 'd', 'rev-whoosh'],
  [L[2].a - 0.05, ({u, T}) => ({bg: 'face', haze: 0.0015, mv: {o: [0.05, 0.03, 0.22 * ease(u / 1.3)], r: -0.03}, cards: [onWall({t: T, head: S(T * 38) * 1.6 - 5, face: {mouth: 'worry', eye: 1.2, lift: 7, brow: 1, look: [5, 7]}}, S(T * 40) * 0.004)]}), 'p', 'heartbeat-loud'],
  [L[3].a - 0.05, ({u, T}) => { const w = u > 0.28; return {bg: 'up', haze: 0.001, mv: {o: [0.2 * u, 0.25 * u, 0.3 * u], r: 0.03 * u}, cards: [onWall({t: T, head: 4, aL: [-138, -300], aR: w ? [120 + S(T * 20) * 26, -345] : [138, -290], face: {mouth: 'smirk', look: [4, -4]}})]}; }, 'u', 'jorho-swish'],
  [L[4].a - 0.05, ({u, T}) => ({bg: 'cling', haze: 0.0015, mv: {o: [0.3 - 0.2 * u, -0.25, 0.45], p: -0.06, r: -0.04}, cards: [onWall({t: T, head: 5, fR: [92 + 26 * Math.abs(S(T * 11)), -26 - 34 * Math.abs(S(T * 11))], face: {mouth: 'smile', look: [3, 7]}})]}), 'l', 'jorho-swish'],
  [L[5].a - 0.05, ({u, T}) => { const w = u * 5; return {bg: 'cling', haze: 0.0015, mv: {o: [-0.1, 0.15 + 0.35 * u, 0.1]}, cards: [onWall({t: T, head: 0, aL: [-120, -300 + 45 * S(w * 3)], aR: [120, -300 - 45 * S(w * 3)], fL: [-52, -14 - 22 * S(w * 3)], fR: [52, -14 + 22 * S(w * 3)], face: {mouth: 'yell', eye: 1.1, look: [0, -5]}}, 0, -0.15 + 0.7 * u)]}; }, 'u', 'jorho-swish'],
  [F(5, 0.55), ({u, T}) => ({bg: 'far', haze: 0.0011, mv: {o: [-4.2 + 4.4 * ease(u / 0.9), -1 + 1.4 * ease(u / 0.9), 8.2 - 8.4 * ease(u / 0.9)], p: 0.1 - 0.05 * ease(u / 0.9)}, cards: [onWall({t: T, aR: [118, -345], face: {mouth: 'smile'}}, 0, 0.35)]}), 'c', 'fast-whoosh'],
  [L[6].a - 0.05, ({u, T}) => ({bg: 'face', haze: 0.0015, mv: {o: [0, 0, 0.3 * ease(u / 1)], r: 0.02}, cards: [onWall({t: T, head: 4, face: {mouth: 'flat', lid: 0.45, look: [-2, 2]}})]}), 'p', 'vine-boom'],
  [F(6, 0.62), ({u, T}) => { const q = seg(u, 0.12, 0.3); return {bg: 'down', haze: 0.0022, mv: {o: [0.1, 0.1 - 0.4 * u, 0.7 + 0.2 * u], r: -0.06 * u + S(u * 40) * 0.012 * Math.exp(-u * 4)}, cards: [onWall({t: T, head: 9, fL: [-62 - 40 * q, -6 - 30 * q * Math.abs(S(T * 16))], aL: [-138 + 60 * q, -300 + 90 * q], face: {...yell, eye: 1.3, look: [4, 7]}}, 0.03 * q, -0.16 * q, -0.22 * q)]}; }, 'd', 'meme-impact'],
  [L[7].a - 0.12, ({u, T}) => ({bg: 'ceiling', mv: {o: [-0.35 + 0.35 * u, 0.1, 0.5 * ease(u / 1.4)], r: 0}, cards: [een({t: T, ...(u < 1.2 ? walk(T * 5, 40) : {}), aL: [-104, -300], aR: [104 + S(T * 12) * 14, -300 - 20 * S(T * 12)], turn: 0.4, face: {mouth: 'smirk', look: [2, -3]}}, {p: [-0.15 + 0.5 * cl(u / 1.2), -1.25, 2.75], h: 1.62, roll: Math.PI, tint: KT, sh: {o: [0, 0.02, -0.015], a: 0.35, b: 9, flat: true}})]}), 'c', 'record-scratch'],
  [F(7, 0.42), ({u, T}) => { const q = (u % 0.42) / 0.42, z = 0.9 * q * (1 - q) * 1.6; return {bg: 'wide', mv: {o: [0.1 * u, 0.1, 0.1 + 0.25 * u], r: -0.02}, cards: [onFloor({t: T, squash: q < 0.12 || q > 0.9 ? 0.3 : -0.12, aL: [-90, -320], aR: [100, -330], face: {mouth: 'yell', eye: 1.1, look: [0, -3]}}, -0.35, -1.15, z)]}; }, 'r', 'jorho-swish'],
  [F(7, 0.72), ({u, T}) => ({bg: 'bite', mv: {o: [-0.02, 0.005, 0.05 + 0.06 * u], r: 0.02}, cards: [behind({t: T, head: S(T * 14) * 7, aL: [-104, -300 + 22 * S(T * 18)], aR: [112, -310 - 22 * S(T * 18)], face: {mouth: 'yell', eye: 1.12, look: [0, 0]}}, -0.85, 1.36, 2.02)]}), 'p', 'anime-wow'],
  [L[8].a - 0.1, ({u, T}) => ({bg: 'wide', mv: {o: [-0.5 + 0.45 * u, 0, 0.35 * u]}, cards: [onFloor({t: T, turn: 0.6, ...walk(T * 5.5, 46), face: {mouth: 'smile', look: [3, 0]}}, -1.45 + 1.05 * u, -1.0)]}), 'l', 'jorho-swish'],
  [L[9].a - 0.05, ({u, T}) => ({bg: 'bite', mv: {o: [-0.13 + 0.05 * u, -0.045, 0.1], p: -0.08, r: 0.03}, cards: [spider(T, T * 7, [1.66 + 0.17 * cl(u / 1.05), -1.76, TZ], 0.145, S(T * 22) * 0.03)]}), 'd', 'jorho-click'],
  [F(9, 0.6), ({u, T}) => ({bg: 'bite', mv: {o: [0.02, 0, 0.04 + 0.04 * u]}, cards: [behind({t: T, head: -7, aR: [74, -262], face: {mouth: 'o', eye: 1.12, look: [-3, 5], lift: 6}}), spider(T, u < 0.5 ? T * 7 : 0, [1.79 + 0.05 * cl(u / 0.5), -1.76, TZ])]}), 'p', 'huh-cat'],
  [L[10].a - 0.05, ({u, T}) => { const e = ease(u / 0.6); return {bg: 'bite', mv: {o: [-0.01, 0.01, 0.06]}, cards: [behind({t: T, head: lerp(-7, -16, e), lean: -10 * e, aR: [74, -262], face: {mouth: 'o', eye: lerp(1.12, 1.3, e), look: [-5, 7], lift: 8}}, lerp(-0.8, -1.02, e), 1.38, 2.1), spider(T, 0, [1.8, -1.76, TZ])]}; }, 'c', 'jorho-swish'],
  [L[11].a - 0.05, ({u, T}) => { const e = ease(u / 0.6); return {bg: 'bite', mv: {o: [-0.14, -0.055, lerp(0.12, 0.16, e)], p: -0.05, r: -0.03}, cards: [spider(T, 0, [1.83, lerp(-1.76, -1.8, e), TZ], lerp(0.145, 0.155, e), -0.12 * e)]}; }, 'p', 'sus-dexter'],
  [L[12].a - 0.05, ({u, T}) => { const j = cl((u - (JUMP - L[12].a + 0.05)) / 0.23), sq = seg(u, 0, 0.3) * (1 - cl(j * 4)); return {bg: 'bite', mv: {o: [0, 0, 0.05], r: S(u * 60) * 0.004}, cards: [behind({t: T, head: 8 * j, aL: [-110, -300], aR: [110, -310], face: {...yell, eye: 1.35, look: [-4, 6]}}, -0.98, 1.38, 2.12), {...spider(T, 0, [1.83, -1.72, TZ + 0.1 * S(j * Math.PI)], 0.145 * (1 - sq * 0.12)), toLens: Math.pow(j, 1.6), sh: j > 0 ? undefined : {o: [0, 0.004, 0.002], a: 0.5, b: 5, flat: true}}]}; }, 'c', 'cinematic-suspense-riser'],
];
const END = JUMP + 0.3; // black when the spider reaches the lens
const words = L.flatMap((l) => (l.w as [string, number, number][]).map(([w, a, b]) => ({w: w.replace(/[.,]/g, '').toUpperCase(), a, b})));
const Cap: React.FC<{t: number}> = ({t}) => { const i = words.findIndex((w, n) => t >= w.a - 0.03 && t < Math.min(w.b + 0.25, (words[n + 1]?.a ?? 1e9) - 0.03)); return i < 0 ? null : <T x={960} y={1015} size={104} k={lerp(0.82, 1, pop(t, words[i].a - 0.03, 0.12))}>{words[i].w}</T>; };
class Stage {
  R: THREE.WebGLRenderer; sc = new THREE.Scene(); cam = new THREE.PerspectiveCamera(40, 16 / 9, 0.02, 2000); plates: Record<string, Plate> = {}; cards = new Map<string, Card>(); cars = new Traffic();
  constructor(c: HTMLCanvasElement) { this.R = new THREE.WebGLRenderer({canvas: c, antialias: true, preserveDrawingBuffer: true}); this.R.setSize(1920, 1080, false); this.R.outputColorSpace = THREE.LinearSRGBColorSpace; this.sc.add(this.cars.g); }
  async draw(f: Fr, dir: string, u: number, first: boolean, t: number) {
    this.cars.g.visible = !!f.haze; if (f.haze) this.cars.at(t, f.haze);
    if (!this.plates[f.bg]) { this.plates[f.bg] = await loadPlate(f.bg); this.sc.add(this.plates[f.bg].mesh); }
    const P = this.plates[f.bg]; for (const k in this.plates) this.plates[k].mesh.visible = k === f.bg; (P.mesh.material as THREE.ShaderMaterial).uniforms.haze.value = f.haze ?? 0;
    const {o = [0, 0, 0], y = 0, p = 0, r = 0, z = 1} = f.mv, w = first ? 0 : 1 - ease(u / 0.17), wy = dir === 'l' ? 0.22 * w : dir === 'r' ? -0.22 * w : 0, wp = dir === 'u' ? -0.16 * w : dir === 'd' ? 0.16 * w : 0;
    const M = P.m.clone().multiply(new THREE.Matrix4().makeTranslation(o[0], o[1], -o[2])).multiply(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(p, y, r, 'YXZ')));
    M.decompose(this.cam.position, this.cam.quaternion, this.cam.scale); this.cam.rotateY(wy); this.cam.rotateX(wp); this.cam.fov = (2 * Math.atan((P.ty * P.spare) / (z * (dir === 'p' ? 1 + 0.22 * w : dir === 'c' ? 1 : 1 + 0.3 * w))) * 180) / Math.PI; this.cam.updateProjectionMatrix(); this.cam.updateMatrixWorld();
    for (const [, c] of this.cards) c.g.visible = false;
    for (const q of f.cards) { let c = this.cards.get(q.key); if (!c) { c = new Card(q.box, q.px ?? 3); this.cards.set(q.key, c); this.sc.add(c.g); } await c.draw(q); c.place(q, this.cam); c.g.visible = true; }
    this.R.render(this.sc, this.cam);
  }
}
export const SpiderTest: React.FC = () => { const fr = useCurrentFrame(), {fps} = useVideoConfig(), t = fr / fps, ref = useRef<HTMLCanvasElement>(null), st = useRef<Stage | null>(null); let i = SHOTS.length - 1; while (i > 0 && t < SHOTS[i][0]) i--; const [a, R, dir] = SHOTS[i], b = SHOTS[i + 1]?.[0] ?? vo.dur, u = t - a;
  useLayoutEffect(() => { const h = delayRender('plate ' + fr, {timeoutInMilliseconds: 110000}); (async () => { await document.fonts.ready; st.current ??= new Stage(ref.current!); await st.current.draw(R({t, u, k: cl(u / (b - a)), T: Math.floor(t * 15 + 0.01) / 15}), dir, u, i === 0, t); continueRender(h); })().catch((e) => cancelRender(e)); }, [fr]);
  const w = i && dir !== 'c' ? 1 - ease(u / 0.17) : 0, dark = t > END ? 1 : 0; const sec = (x: number) => Math.max(0, Math.round(x * fps));
  return <AbsoluteFill style={{background: '#000'}}><canvas ref={ref} width={1920} height={1080} style={{width: 1920, height: 1080, filter: `${w > 0.06 ? `blur(${w * 8}px) ` : ''}contrast(1.07) saturate(1.08)`}} />
    <svg viewBox="0 0 1920 1080" width={1920} height={1080} style={{position: 'absolute'}}><defs><radialGradient id="vg" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stopColor="#000" stopOpacity={0} /><stop offset="1" stopColor="#000" stopOpacity={0.45} /></radialGradient></defs><rect width={1920} height={1080} fill="url(#vg)" />{i === 10 && u < 0.14 && <rect width={1920} height={1080} fill="#fff" opacity={1 - u / 0.14} />}<rect width={1920} height={1080} fill="#000" opacity={dark} /><Cap t={t} /></svg>
    <Audio src={staticFile('stick/spider_test.wav')} />
    <Sequence durationInFrames={sec(SHOTS[10][0])} layout="none"><Audio src={staticFile('stick/wind.wav')} volume={(f) => 0.5 * cl(f / 5)} /></Sequence>
    <Sequence from={sec(SHOTS[10][0] + 0.25)} durationInFrames={sec(L[11].b - SHOTS[10][0])} layout="none"><Audio src={staticFile('music/Sneaky_Snitch.mp3')} volume={0.13} /></Sequence>
    {SHOTS.map((s, n) => s[3] && <Sequence key={n} from={sec(s[0] - 0.04)} durationInFrames={sec(s[3].includes('riser') ? END - s[0] : 1.4)} layout="none"><Audio src={staticFile(`sfx/${s[3]}.mp3`)} volume={/boom|impact|riser/.test(s[3]) ? 0.34 : /anime|sus|huh/.test(s[3]) ? 0.16 : 0.26} /></Sequence>)}
    <Sequence from={sec(END)} layout="none"><Audio src={staticFile('sfx/808-boom.mp3')} volume={0.5} /></Sequence></AbsoluteFill>; };
