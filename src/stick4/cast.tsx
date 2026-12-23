// The cast and effects shared by parts 7 to 12 of script 002: Een with his spider hairs, cat, fly, spiders, silk, rings, wind, dust.
import React from 'react';
import {Cat} from '../stick/cat';
import {Fly} from '../stick/fly';
import {Jumper} from '../stick/jumper';
import {Spider} from '../stick/spider';
import {cl, ease, INK, lerp} from '../stick/rig';
import {een as een0} from './film';
import type {CardP, ThreadP, V} from './world';
const S = Math.sin;
export type E = Parameters<typeof een0>[0];
export const KT: V = [0.95, 0.88, 0.8], KN: V = [0.78, 0.78, 0.95], CT: V = [1, 0.95, 0.88], NIGHT: V = [0.46, 0.52, 0.82], BT: V = [1, 0.88, 0.78], DARK: V = [0.03, 0.03, 0.06];
export const yell = {mouth: 'yell', eye: 1.25, lift: 8, brow: 1} as const, scared = {mouth: 'worry', eye: 1.4, lift: 8, brow: 1} as const, OPEN = {eyes: 6, part: 1} as const;
export const een = (p: E, at: Parameters<typeof een0>[1]) => een0({hair: 1, ...p}, at);
/** standing on ground at height g, z above it */
export const on = (g: number, tint: V) => (p: E, x: number, y: number, z = 0, more: Partial<CardP> = {}): CardP => een(p, {p: [x, y, g + z], sh: {o: [0, 0.02, 0.012 - z], a: 0.42 * cl(1 - z / 2), b: 9 + z * 6, flat: true}, tint, ...more});
export const flat = (a = 0.45): CardP['sh'] => ({o: [0, 0.004, 0.002], a, b: 5, flat: true});
export const cat = (p: Parameters<typeof Cat>[0], at: V, h = 0.57, tint = KT, more: Partial<CardP> = {}): CardP => ({key: 'cat', box: [-230, -345, 460, 365], px: 3, h, p: at, el: <Cat {...p} />, tint, sh: flat(), ...more});
export const jump = (p: Parameters<typeof Jumper>[0], at: V, h = 0.5, roll = 0, key = 'jmp', more: Partial<CardP> = {}): CardP => ({key, box: [-300, -310, 600, 330], px: 3, h, p: at, el: <Jumper {...p} />, tint: CT, roll, sh: {o: [0, 0.01, 0.004], a: 0.5, b: 6, flat: true}, ...more});
export const spid = (t: number, step: number, p: V, h = 0.15, roll = 0, tint = CT, more: Partial<CardP> = {}): CardP => ({key: 'sp', box: [-200, -240, 400, 260], px: 4, h, roll, p, el: <Spider x={0} y={0} t={t} step={step} />, tint, sh: flat(0.5), ...more});
export const fly = (t: number, p: V, h: number, flip = false, tint = CT): CardP => ({key: 'fly', box: [-90, -100, 180, 160], px: 4, h, p, el: <Fly t={t} flip={flip} />, tint});
export const ring = (c: V, r: number, a: number, w = 3, flatOn = false): ThreadP => ({pts: Array.from({length: 25}, (_, i) => { const x = Math.cos((i / 24) * Math.PI * 2) * r, y = S((i / 24) * Math.PI * 2) * r; return (flatOn ? [c[0] + x, c[1] + y, c[2]] : [c[0] + x, c[1], c[2] + y]) as V; }), a, w, col: [0.9, 0.95, 1]});
export const rings = (c: V, t: number, n: number, max: number, speed = 1.6, flatOn = false): ThreadP[] => Array.from({length: n}, (_, i) => { const k = (t * speed + i / n) % 1; return ring(c, 0.04 + k * max, (1 - k) * 0.85, 3, flatOn); });
/** wind lines from a to b (they wave), spread s metres */
export const gust = (t: number, a: V, b: V, s = 1.2, n = 10, speed = 1.8, w = 3.6): ThreadP[] => Array.from({length: n}, (_, i) => { const k = (t * speed + i * 0.37) % 1.25, dz = ((i * 0.618) % 1 - 0.5) * s, dy = ((i * 0.41) % 1 - 0.5) * s * 0.6, at = (v: number): V => [lerp(a[0], b[0], v), lerp(a[1], b[1], v) + dy, lerp(a[2], b[2], v) + dz + 0.07 * s * S(v * 9 + i)]; return {pts: [at(k - 0.28), at(k - 0.19), at(k - 0.1), at(k)], w, a: 0.8 * S(cl(k / 1.25) * Math.PI), col: [0.94, 0.97, 1]}; });
/** straight speed lines along d, around c */
export const speed = (t: number, c: V, d: V, s = 1.5, n = 14): ThreadP[] => Array.from({length: n}, (_, i) => { const k = ((t * 3.2 + i * 0.29) % 1) * 2 - 1, a = i * 2.4, q: V = [c[0] + Math.cos(a) * s * (0.6 + (i % 3) * 0.25), c[1] + 0.2, c[2] + S(a) * s * (0.6 + (i % 4) * 0.2)]; return {pts: [[q[0] + d[0] * (k - 0.3), q[1] + d[1] * (k - 0.3), q[2] + d[2] * (k - 0.3)], [q[0] + d[0] * k, q[1] + d[1] * k, q[2] + d[2] * k]] as V[], w: 3.4, a: 0.7 * (1 - Math.abs(k)), col: [1, 1, 1]}; });
export const silk = (pts: V[], w = 2, glint = -1, a = 1): ThreadP => ({pts, w, glint, a});
/** dust cloud, k 0..1 */
export const dust = (k: number, p: V, h = 2, tint = CT): CardP => ({key: 'dust', box: [-260, -200, 520, 230], px: 2, h, p, tint, op: 1 - ease((k - 0.45) / 0.55), el: <g>{Array.from({length: 11}, (_, i) => { const a = (i / 10) * Math.PI, r = lerp(30, 175, ease(k * 1.4)); return <circle key={i} cx={Math.cos(a) * r} cy={-S(a) * r * 0.42 - 22} r={lerp(20, 44, k) * (0.75 + (i % 3) * 0.2)} fill="#e9dfd0" stroke={INK} strokeWidth={5} />; })}</g>});
export const Shoe = () => <g stroke={INK} strokeWidth={6} strokeLinejoin="round"><path d="M-24,-26 L22,-26 Q40,-24 40,-6 L40,0 L-24,0Z" fill="#fdfbf8" /><path d="M-24,-8 L40,-8" strokeWidth={5} /></g>;
export const thing = (key: string, el: React.ReactNode, box: CardP['box'], p: V, h: number, more: Partial<CardP> = {}): CardP => ({key, box, px: 4, h, p, el: el as never, tint: CT, ...more});
/** an orb web facing the camera: middle c, radius r; push = how far the middle is pressed in along y */
export const web = (c: V, r: number, k = 1, w = 2.6, push = 0, sway = 0): ThreadP[] => { const N = 14, at = (i: number, q: number): V => { const a = (i / N) * Math.PI * 2 + 0.1, e = 1 + 0.12 * S(i * 2.3), d = push * (1 - q) * (1 - q); return [c[0] + Math.cos(a) * r * q * e + sway * (1 - q), c[1] + d, c[2] + S(a) * r * q * e]; };
  return [...Array.from({length: N}, (_, i) => ({pts: [at(i, 0), at(i, 0.5 * k), at(i, 1.25 * k)], w: w * 1.2, a: 1, glint: -1})), ...Array.from({length: 8}, (_, j) => (j + 1) / 8).filter((q) => q <= k).map((q) => ({pts: Array.from({length: N * 2 + 1}, (_, i) => i % 2 ? (([a, b]) => a.map((v, n) => ((v + b[n]) / 2 - c[n]) * 0.95 + c[n]) as V)([at((i - 1) / 2, q), at((i + 1) / 2, q)]) : at(i / 2, q)), w, a: 0.9, glint: -1}))]; };
