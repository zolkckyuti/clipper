// Shared by every part of a long stickman video: the 3D stage, the drawn characters as cards, one-word captions, whip cuts, sounds, music.
// A part = a list of shots ([start, picture, entrance, sound, volume]) over a voice file made by stick/vo_el.py.
import React, {useLayoutEffect, useRef} from 'react';
import * as THREE from 'three';
import {AbsoluteFill, Audio, cancelRender, continueRender, delayRender, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {Een, type EenP} from '../stick/een';
import {Spider} from '../stick/spider';
import {T} from '../stick/HalfOpen';
import {cl, ease, lerp, pop} from '../stick/rig';
import {Traffic} from './traffic';
import {Card, type CardP, loadPlate, type Plate, Threads, type ThreadP, type V} from './world';
/** camera move from the plate's own camera: o = metres right, up, forward; y, p, r = turn, tilt, roll (radians); z = zoom */
export type Mv = {o?: V; y?: number; p?: number; r?: number; z?: number};
/** put a point p (metres) at x, y of the picture (-1..1, y up) with m metres of height in view: the camera turns and zooms by itself */
export type Aim = {p: V; x: number; y: number; m: number; /** a room: metres from the camera to its back wall */ wall?: number};
export type Fr = {bg: string; aim?: Aim; /** below 1 lifts the shadows of the set */ gam?: number; mv: Mv; cards: CardP[]; haze?: number; threads?: ThreadP[]; /** light on the whole picture: 1 = normal */ lit?: number; /** colour washed over the picture */ wash?: string; /** seconds for the passing cars, when their time is not the film's (a frozen street) */ ct?: number; /** colour left in the background, 0..1 */ sat?: number};
export type C = {t: number; u: number; k: number; T: number};
export type Dir = 'l' | 'r' | 'u' | 'd' | 'p' | 'c';
/** [start, picture, entrance: whip left/right/up/down, punch, cut, sound, its volume] */
export type Shot = [number, (c: C) => Fr, Dir, string?, number?];
export const BOX: CardP['box'] = [-225, -490, 450, 510], SP: CardP['box'] = [-200, -240, 400, 260];
export const een = (p: Partial<EenP> & {t: number}, at: Partial<CardP> & {p: V}): CardP => ({key: 'een', box: BOX, px: 3, h: 1.72, el: <Een id="e" x={0} y={0} cut {...p} />, ...at});
export const KT: V = [0.95, 0.88, 0.8];
export const onFloor = (p: Partial<EenP> & {t: number}, x: number, y: number, z = 0): CardP => een(p, {p: [x, y, z], sh: {o: [0, 0.02, 0.012 - z], a: 0.42 * (1 - z), b: 9, flat: true}, tint: KT});
export const behind = (p: Partial<EenP> & {t: number}, y = -0.8, h = 1.36, x = 2.1): CardP => een(p, {p: [x, y, 0], h, tint: KT});
export const spider = (t: number, step: number, p: V, h = 0.145, roll = 0): CardP => ({key: 'sp', box: SP, px: 4, h, roll, p, el: <Spider x={0} y={0} t={t} step={step} />, tint: KT, sh: {o: [0, 0.004, 0.002], a: 0.5, b: 5, flat: true}});
/** a real-looking thing (tools/bl/prop.py), size = metres of the whole picture; p = its middle */
export const prop = (name: string, p: V, size: number, roll = 0, more: Partial<CardP> = {}): CardP => ({key: 'pr_' + name, box: [-205, -205, 410, 410], px: 1.7, h: size, roll, p, el: <g />, pic: `stick/props/${name}.png`, ...more});
export class Stage {
  R: THREE.WebGLRenderer; sc = new THREE.Scene(); cam = new THREE.PerspectiveCamera(40, 16 / 9, 0.02, 2000); plates: Record<string, Plate> = {}; cards = new Map<string, Card>(); cars = new Traffic(); th = new Threads();
  constructor(c: HTMLCanvasElement) { this.R = new THREE.WebGLRenderer({canvas: c, antialias: true, preserveDrawingBuffer: true}); this.R.setSize(1920, 1080, false); this.R.outputColorSpace = THREE.LinearSRGBColorSpace; this.sc.add(this.cars.g, this.th.g); }
  async draw(f: Fr, dir: string, u: number, first: boolean, t: number) {
    /* side-on kerb view: a lane runs between camera and pavement, so moving cars would cover him */ this.cars.g.visible = !!f.haze && !(f.bg === 'kerbx' && f.sat === undefined); if (this.cars.g.visible && f.haze) this.cars.at(f.ct ?? t, f.haze);
    if (!this.plates[f.bg]) { this.plates[f.bg] = await loadPlate(f.bg); this.sc.add(this.plates[f.bg].mesh); }
    const P = this.plates[f.bg]; for (const k in this.plates) this.plates[k].mesh.visible = k === f.bg; (P.mesh.material as THREE.ShaderMaterial).uniforms.haze.value = f.haze ?? 0; (P.mesh.material as THREE.ShaderMaterial).uniforms.sat.value = f.sat ?? 1; (P.mesh.material as THREE.ShaderMaterial).uniforms.gam.value = f.gam ?? 1;
    let {o = [0, 0, 0], y = 0, p = 0, z = 1} = f.mv; const r = f.mv.r ?? 0;
    if (f.aim) { const a = f.aim, q = new THREE.Vector3(...a.p).applyMatrix4(P.m.clone().multiply(new THREE.Matrix4().makeTranslation(o[0], o[1], -o[2])).invert()), d = Math.max(0.3, -q.z), ty = P.ty * 0.985, tx = (ty * 16) / 9, tv = Math.min(a.m / 2 / d, ty), th = (tv * 16) / 9, lim = (v: number, m: number) => Math.max(-m, Math.min(m, v)); z = (P.ty * P.spare) / tv; o = [...o] as V;
      if (a.wall) { const D = a.wall; o[0] = lim(o[0] + q.x - a.x * th * d, D * (tx - th)); o[1] = lim(o[1] + q.y - a.y * tv * d, D * (ty - tv)); } // a room: the camera slides, and never past the edge of the painted set
      else { y = lim(Math.atan(a.x * th) - Math.atan(q.x / d), Math.atan(tx) - Math.atan(th)); p = lim(Math.atan(q.y / d) - Math.atan(a.y * tv), Math.atan(ty) - Math.atan(tv)); } }
    const w = first ? 0 : 1 - ease(u / 0.17), wy = dir === 'l' ? 0.22 * w : dir === 'r' ? -0.22 * w : 0, wp = dir === 'u' ? -0.16 * w : dir === 'd' ? 0.16 * w : 0;
    const M = P.m.clone().multiply(new THREE.Matrix4().makeTranslation(o[0], o[1], -o[2])).multiply(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(p, y, r, 'YXZ')));
    M.decompose(this.cam.position, this.cam.quaternion, this.cam.scale); this.cam.rotateY(wy); this.cam.rotateX(wp); this.cam.fov = (2 * Math.atan((P.ty * P.spare) / (z * (dir === 'p' ? 1 + 0.22 * w : dir === 'c' ? 1 : 1 + 0.3 * w))) * 180) / Math.PI; this.cam.updateProjectionMatrix(); this.cam.updateMatrixWorld();
    for (const [, c] of this.cards) c.g.visible = false;
    for (const q of f.cards) { let c = this.cards.get(q.key); if (!c) { c = new Card(q.box, q.px ?? 3); this.cards.set(q.key, c); this.sc.add(c.g); } await c.draw(q); c.place(q, this.cam); c.g.visible = true; }
    this.th.set(f.threads ?? [], this.cam); this.R.render(this.sc, this.cam);
  }
}
type Vo = {dur: number; lines: {t: string; a: number; b: number; w: (string | number)[][]}[]};
/** one part: sounds = extra [second, file, volume, length]; music = [from, to, file, volume]; over = drawn on top */
export const Film: React.FC<{vo: Vo; wav: string; shots: Shot[]; sounds?: [number, string, number, number?][]; music?: [number, number, string, number][]; over?: (t: number) => React.ReactNode}> = ({vo, wav, shots, sounds = [], music = [], over}) => {
  const fr = useCurrentFrame(), {fps} = useVideoConfig(), t = fr / fps, ref = useRef<HTMLCanvasElement>(null), st = useRef<Stage | null>(null); let i = shots.length - 1; while (i > 0 && t < shots[i][0]) i--; const [a, R, dir] = shots[i], b = shots[i + 1]?.[0] ?? vo.dur, u = t - a, sec = (x: number) => Math.max(0, Math.round(x * fps)), F = R({t, u, k: cl(u / (b - a)), T: Math.floor(t * 15 + 0.01) / 15});
  const words = React.useMemo(() => vo.lines.flatMap((l) => (l.w as [string, number, number][]).map(([w, x, y]) => ({w: w.replace(/[.,?!:"“”]/g, '').toUpperCase(), a: x, b: y}))), [vo]);
  useLayoutEffect(() => { const h = delayRender('plate ' + fr, {timeoutInMilliseconds: 110000}); (async () => { await document.fonts.ready; st.current ??= new Stage(ref.current!); await st.current.draw(F, dir, u, i === 0, t); continueRender(h); })().catch((e) => cancelRender(e)); }, [fr]);
  const w = i && dir !== 'c' ? 1 - ease(u / 0.17) : 0, n = words.findIndex((q, k) => t >= q.a - 0.03 && t < Math.min(q.b + 0.25, (words[k + 1]?.a ?? 1e9) - 0.03));
  return <AbsoluteFill style={{background: '#000'}}><canvas ref={ref} width={1920} height={1080} style={{width: 1920, height: 1080, filter: `${w > 0.06 ? `blur(${w * 8}px) ` : ''}${F.lit !== undefined && F.lit !== 1 ? `brightness(${F.lit}) ` : ''}contrast(1.07) saturate(1.08)`}} />
    <svg viewBox="0 0 1920 1080" width={1920} height={1080} style={{position: 'absolute'}}><defs><radialGradient id="vg" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stopColor="#000" stopOpacity={0} /><stop offset="1" stopColor="#000" stopOpacity={0.45} /></radialGradient></defs>{F.wash && <rect width={1920} height={1080} fill={F.wash} />}<rect width={1920} height={1080} fill="url(#vg)" />{over?.(t)}
      {n >= 0 && <T x={960} y={1015} size={104} k={lerp(0.82, 1, pop(t, words[n].a - 0.03, 0.12))}>{words[n].w}</T>}</svg>
    <Audio src={staticFile(wav)} />
    {music.map(([x, y, f, v], k) => <Sequence key={'m' + k} from={sec(x)} durationInFrames={sec(y - x)} layout="none"><Audio src={staticFile(`music/${f}.mp3`)} volume={(q) => v * cl(q / 6) * cl((sec(y - x) - q) / 8)} /></Sequence>)}
    {[...shots.map((s) => s[3] && ([s[0] - 0.04, s[3], s[4] ?? 0.24, 1.4] as [number, string, number, number])), ...sounds].map((s, k) => s && <Sequence key={k} from={sec(s[0])} durationInFrames={sec(s[3] ?? 1.4)} layout="none"><Audio src={staticFile(`sfx/${s[1]}.mp3`)} volume={s[2]} /></Sequence>)}</AbsoluteFill>; };
