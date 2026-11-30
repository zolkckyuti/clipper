// Blocky story #5 — "In this town, everybody goes out partying… except me." (walls-and-giants parody, 1080x1920, 30 fps, ~75 s)
// Structure/pacing modeled on the user's reference TikTok (first-person deadpan narrator, "huss" refrain, "while you were out partying"
// payoff, callback twist). Names are altered parodies (Aren, Armen, Mikaso, Captain Leevi; Walls Marie/Rosie/Tina); all designs are ours.
// Main character = the user's own avatar rebuilt in our block style (white cap, black hair, bandana, striped long-sleeve, fanny pack, duffel).
// VO: ElevenLabs "Will – Relaxed Optimist" (eleven_v4), pauses tightened to <=0.33 s.
import React from 'react';
import {loadFont} from '@remotion/fonts';
import {ThreeCanvas} from '@remotion/three';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Avatar, Baseplate, Bread, Cam, House, Road, Sky, Tree, blinkAt, clamp01, ease, easeOut, idlePose, lerp, lerp3, loadWords, plastic, prog, signTex, walkPose,
  type Expr, type Look, type V3} from './kit';
import raw from './vo_titan.words.json';

loadFont({family: 'Montserrat', url: staticFile('Montserrat-Black.woff2'), weight: '800'});
const FPS = 30;
const OFF = 250;
const W = loadWords(raw, OFF);
/** first occurrence of `word` at or after `from` ms (VO time, before OFF) */
const at = (word: string, from = 0) => {
  const q = word.replace(/[.,!?]/g, '').toLowerCase();
  const hit = W.find((w) => w.at >= from + OFF && w.t.replace(/[.,!?]/g, '').toLowerCase() === q);
  if (!hit) throw new Error(`word ${word} after ${from} not found`);
  return hit.at;
};
const H = (from: number) => at('Huss', from);
export const TITAN_MS = W[W.length - 1].end + 1400;

const S = {
  town: 0, huss1: H(0), walls3: at('We'), outside: at('Outside'), giantFace: at('Big'), party: at('Nobody'), rave: at('Wall', 20000), karaoke: at('Wall', 21800),
  snacks: at('Even', 23000), armen: at('My'), mikaso: at('Mikaso'), leevi: at('Even', 30000), notme: at('But'), huss2: H(34000), day: at('Day'), huss3: H(39000),
  bigparty: at('Then', 40000), head: at('At'), stopped: at('The', 48500), swords: at('Then', 51000), huss4: H(53500), swing: at('I', 55800), almost: at('Ahh'),
  got: at('Got'), armen2: at('Armen', 61500), truth: at('I', 65000), partying: at('While'), training: at('The', 67700), giants: at('And', 70000), end: H(73000), stop: TITAN_MS,
};
type K = keyof typeof S;
const ORDER = (Object.keys(S) as K[]).filter((k) => k !== 'stop');

// ---- cast
const AREN: Look = {skin: '#cc8e69', shirt: '#151515', stripes: ['#151515', '#9a9a9a', '#e9e9e9', '#151515', '#4a4a4a'], pants: '#8f8f8f', shoes: '#f4f4f4',
  hair: 'cap', capColor: '#f2f2f2', capHair: '#0d0d0d', mask: '#141414', strap: '#0f0f0f', bag: '#222', hood: '#3b3b3b'};
const ARMEN: Look = {shirt: '#c79a6b', pants: '#ece4d2', hair: 'short', hairColor: '#f0cf6e', shoes: '#4a3020', partyHat: '#3ec1ff'};
const MIKASO: Look = {shirt: '#5d4636', pants: '#ece4d2', hair: 'bun', hairColor: '#111', shoes: '#4a3020', partyHat: '#ff5fa2'};
const LEEVI: Look = {shirt: '#e9e9e9', pants: '#2c2c2c', hair: 'short', hairColor: '#111', shoes: '#111', tie: '#f5f5f5', partyHat: '#9be15d'};
const GUARD: Look = {shirt: '#4b5d3a', pants: '#3b3b2e', hair: 'cap', capColor: '#4b5d3a', shoes: '#222'};
const TOWN: Look[] = [{shirt: '#e74c3c', pants: '#2c3e50', hair: 'bun', hairColor: '#222', partyHat: '#f1c40f'}, {shirt: '#2980b9', pants: '#7f8c8d', hair: 'cap', capColor: '#f1c40f'},
  {shirt: '#f1c40f', pants: '#34495e', hair: 'long', hairColor: '#e67e22', skin: '#c68642', partyHat: '#9b59b6'}, {shirt: '#ecf0f1', pants: '#2d3436', hair: 'short', hairColor: '#111', skin: '#8d5524'},
  {shirt: '#9b59b6', pants: '#2c3e50', hair: 'long', hairColor: '#111', partyHat: '#1abc9c'}, {shirt: '#16a085', pants: '#34495e', hair: 'short', hairColor: '#7b4a12'}];
const GIANT: Look = {skin: '#d9a07a', shirt: '#d9a07a', pants: '#8b6a4e', hair: 'short', hairColor: '#5a3b24', shoes: '#d9a07a'};
const GIANT2: Look = {skin: '#c98a6a', shirt: '#c98a6a', pants: '#6d6d4e', hair: 'none', shoes: '#c98a6a'};

// ---- world
const R = 46, WH = 20;
const stone = plastic('#9c958a', 0.95), stoneDark = plastic('#7d776d', 0.95);
const Ring = ({r = R, h = WH, n = 56, glow}: {r?: number; h?: number; n?: number; glow?: number}) => <group>
  {Array.from({length: n}, (_, i) => { const a = (i / n) * Math.PI * 2;
    return <group key={i} position={[Math.sin(a) * r, 0, Math.cos(a) * r]} rotation={[0, a, 0]}>
      <mesh position={[0, h / 2, 0]} material={i % 2 ? stone : stoneDark} castShadow receiveShadow><boxGeometry args={[(2 * Math.PI * r) / n + 0.3, h, 4]} /></mesh>
      <mesh position={[0, h + 0.8, 1.4]} material={stoneDark}><boxGeometry args={[2, 1.6, 1.2]} /></mesh>
    </group>; })}
  {glow ? <mesh position={[0, h + 1.8, 0]} rotation={[-Math.PI / 2, 0, 0]}><ringGeometry args={[r - 2.5, r + 2.5, 96]} /><meshBasicMaterial color="#ffe135" transparent opacity={glow * 0.85} toneMapped={false} /></mesh> : null}
</group>;
const Label = ({text, position, s = 1, bg = '#d6336c'}: {text: string; position: V3; s?: number; bg?: string}) =>
  <sprite position={position} scale={[16 * s, 4 * s, 1]}><spriteMaterial map={signTex(text, bg)} depthTest={false} transparent /></sprite>;
const Night = ({party = 0, o = 0, moon = true}: {party?: number; o?: number; moon?: boolean}) => <>
  <Sky top="#070b24" bottom="#2b2350" sun={0.38} />
  {moon && <mesh position={[-60, 70, -120]}><sphereGeometry args={[6, 24, 16]} /><meshBasicMaterial color="#fffbe8" toneMapped={false} /></mesh>}
  {party > 0 && [0, 1, 2, 3].map((i) => { const a = o / 600 + i * 1.57;
    return <pointLight key={i} position={[Math.cos(a) * 8, 7, Math.sin(a) * 8 - 2]} color={['#ff2d95', '#22d3ee', '#a3e635', '#facc15'][i]} intensity={70 * party} distance={30} />; })}
</>;
const Bunting = ({z = -3, w = 24, y = 8}: {z?: number; w?: number; y?: number}) => <group position={[0, y, z]}>
  {Array.from({length: 14}, (_, i) => <mesh key={i} position={[-w / 2 + (i + 0.5) * (w / 14), -0.25 * Math.sin((i / 13) * Math.PI), 0]} rotation={[0, 0, Math.PI]}>
    <coneGeometry args={[0.5, 1, 3]} /><meshStandardMaterial color={['#ff2d95', '#22d3ee', '#facc15', '#a3e635'][i % 4]} emissive={['#ff2d95', '#22d3ee', '#facc15', '#a3e635'][i % 4]} emissiveIntensity={0.6} /></mesh>)}
</group>;
const Town = ({night = true, sign}: {night?: boolean; sign?: string}) => <>
  <Baseplate color={night ? '#2f5d2a' : '#4caf3c'} />
  <Road z={8} len={2 * R} />
  <House position={[-16, 0, -6]} wall="#f6e7c8" roof="#c0392b" />
  <House position={[0, 0, -10]} wall="#dfe9f5" roof="#2c3e50" w={13} sign={sign} signColor="#d6336c" />
  <House position={[16, 0, -6]} wall="#f9d9c6" roof="#16a085" />
  <House position={[-26, 0, 20]} wall="#e8dcc0" roof="#8e44ad" rotY={1.2} />
  <House position={[26, 0, 20]} wall="#dfe6c8" roof="#d35400" rotY={-1.2} />
  <Tree position={[-30, 0, -2]} /><Tree position={[30, 0, -3]} s={1.15} /><Tree position={[8, 0, -1]} s={0.8} />
  <Ring />
</>;
const dance = (o: number, i: number) => idlePose(o, {armL: 2.6 + 0.5 * Math.sin(o / 140 + i), armR: 2.6 + 0.5 * Math.sin(o / 140 + i + 2), bob: Math.abs(Math.sin(o / 160 + i)) * 0.5, headTilt: 0.2 * Math.sin(o / 200 + i)});
const Sword = ({glow = 0, left = false}: {glow?: number; left?: boolean}) => <group position={[0, -1.75, 0.2]} rotation={[Math.PI / 2, 0, left ? 0.15 : -0.15]}>
  <mesh position={[0, 0.1, 0]} material={plastic('#2b2b2b')}><boxGeometry args={[0.28, 0.8, 0.28]} /></mesh>
  <mesh position={[0, 0.55, 0]} material={plastic('#8a8a8a')}><boxGeometry args={[0.9, 0.16, 0.3]} /></mesh>
  <mesh position={[0, 2.7, 0]}><boxGeometry args={[0.32, 4.2, 0.08]} /><meshStandardMaterial color="#dfe6ee" metalness={0.8} roughness={0.2} emissive="#7fd3ff" emissiveIntensity={glow * 2.5} /></mesh>
</group>;
const Mic = () => <group position={[0, -1.9, 0.4]} rotation={[1.2, 0, 0]}><mesh material={plastic('#222')}><cylinderGeometry args={[0.12, 0.12, 1.1, 10]} /></mesh>
  <mesh position={[0, 0.7, 0]} material={plastic('#9aa')}><sphereGeometry args={[0.28, 14, 10]} /></mesh></group>;
const Firework = ({o, t0, position, color}: {o: number; t0: number; position: V3; color: string}) => { const k = ((o - t0) % 1400) / 1400; if (o < t0) return null;
  return <group position={position}>{Array.from({length: 14}, (_, i) => { const a = (i / 14) * Math.PI * 2, r = easeOut(k) * 7;
    return <mesh key={i} position={[Math.cos(a) * r, Math.sin(a) * r - k * k * 3, 0]}><sphereGeometry args={[0.35, 8, 6]} /><meshBasicMaterial color={color} transparent opacity={1 - k} toneMapped={false} /></mesh>; })}</group>; };
const Giant = ({look = GIANT, position, rotY = Math.PI, scale = 6, o, expr = 'grin', pose}: {look?: Look; position: V3; rotY?: number; scale?: number; o: number; expr?: Expr; pose?: ReturnType<typeof idlePose>}) =>
  <Avatar look={look} scale={scale} position={position} rotY={rotY} pose={pose ?? idlePose(o)} expr={expr} blink={blinkAt(o, 3)} />;

// ---- shot helpers
const t01 = (o: number, k: K) => { const i = ORDER.indexOf(k); const b = i < ORDER.length - 1 ? S[ORDER[i + 1]] : S.stop; return clamp01((o - S[k]) / (b - S[k])); };
const hussPunch = (o: number, from: number, to: number) => W.filter((w) => /^huss/i.test(w.t) && w.at >= from && w.at < to).reduce((a, w) => a + Math.max(0, 1 - Math.abs(o - w.at - 100) / 240), 0);
const swingArm = (o: number, from: number, to: number) => { const hs = W.filter((w) => /^huss/i.test(w.t) && w.at >= from && w.at < to); let v = 0.6;
  hs.forEach((w) => { const d = (o - w.at + 120) / 260; if (d > 0 && d < 1) v = lerp(3.0, 0.4, easeOut(d)); }); return v; };
const ArenTrain = ({o, from, to, cam = 0}: {o: number; from: number; to: number; cam?: number}) => { const p = hussPunch(o, from, to), arm = swingArm(o, from, to);
  return <><Night /><Cam p={[lerp(3.6, 2.6, cam), 6.0, 10 - p * 0.9]} l={[0, 5.0, 0]} fov={42 - p * 3} /><Town />
    <pointLight position={[3, 9, 6]} intensity={45} color="#a9c1ff" distance={25} />
    <Avatar look={AREN} position={[0, 0, 0]} rotY={0.35} pose={idlePose(o, {armR: arm, lean: 0.08, bob: 0.06 * Math.sin(o / 120)})} expr="angry" blink={blinkAt(o, 4)}><Sword /></Avatar>
  </>; };
const CloseUp = ({o, look, expr, party = 1, dancing = true, k, extra}: {o: number; look: Look; expr: Expr; party?: number; dancing?: boolean; k: number; extra?: React.ReactNode}) => <>
  <Night party={party} o={o} /><Cam p={[lerp(2.4, 1.8, ease(k)), 5.9, lerp(9, 7.4, ease(k))]} l={[0, 5.3, 0]} fov={40} /><Town sign="PARTY" /><Bunting z={-4} />
  <Avatar look={look} position={[0, 0, 0]} rotY={0.25} pose={dancing ? dance(o, 1) : idlePose(o, {armL: 0.9, armR: 0.9, armLOut: -0.5, armROut: -0.5})} expr={expr} blink={blinkAt(o, 2)} />
  {extra}
</>;

const Shot = ({id, o}: {id: K; o: number}) => {
  const k = t01(o, id);
  switch (id) {
    case 'town': return <><Night party={0.8} o={o} /><Cam p={lerp3([0, 70, 95], [6, 14, 26], ease(k))} l={lerp3([0, 3, 0], [4, 9, 6], ease(k))} fov={46} /><Town sign="PARTY" /><Bunting z={-4} />
      {TOWN.map((lk, i) => <Avatar key={i} look={lk} position={[-7.5 + (i % 3) * 7.5, 0, -1 + Math.floor(i / 3) * 4]} pose={dance(o, i)} expr="grin" />)}
      <House position={[5, 0, 6]} w={8} d={6} h={6} wall="#cfd6e0" roof="#34495e" />
      <Avatar look={AREN} position={[5, 7.6, 6]} rotY={0.5} pose={idlePose(o)} expr="sad" blink={blinkAt(o, 4)} /></>;
    case 'huss1': return <ArenTrain o={o} from={S.huss1} to={S.walls3} />;
    case 'walls3': { const lit = (w: string) => clamp01((o - at(w, 9000) + 100) / 300);
      const m = lit('Marie'), ro = lit('Rosie'), ti = lit('Tina');
      return <><Night moon={false} /><Cam p={lerp3([0, 260, 200], [0, 220, 150], ease(k))} l={[0, 0, 0]} fov={50} /><Baseplate size={700} color="#2f5d2a" />
        <Ring r={120} h={26} n={72} glow={m * (1 - ro)} /><Ring r={80} h={24} n={64} glow={ro * (1 - ti)} /><Ring r={R} glow={ti} />
        {m > 0 && <Label text="WALL MARIE" position={[0, 45, 120]} s={2.2} />}{ro > 0 && <Label text="WALL ROSIE" position={[0, 40, 80]} s={2} bg="#2b8a3e" />}
        {ti > 0 && <Label text="WALL TINA" position={[0, 35, R]} s={1.8} bg="#1c7ed6" />}</>; }
    case 'outside': return <><Sky top="#5b6a85" bottom="#c9cfd6" fog={['#b9c0ca', 50, 200]} sun={0.7} /><Cam p={lerp3([0, WH + 9, R - 14], [0, WH + 7, R - 6], ease(k))} l={[0, 24, R + 80]} fov={56} />
      <Baseplate color="#5d6e4e" /><Ring /><Avatar look={AREN} position={[2.5, WH, R + 1]} rotY={Math.PI} pose={idlePose(o)} />
      <Giant position={[-20, 0, R + 70]} rotY={Math.PI + 0.3} scale={7} o={o} pose={walkPose(o, 0.25)} />
      <Giant look={GIANT2} position={[26, 0, R + 95]} rotY={Math.PI - 0.4} scale={6} o={o + 500} pose={walkPose(o + 500, 0.22)} expr="smile" /></>;
    case 'giantFace': return <><Sky top="#5b6a85" bottom="#c9cfd6" fog={['#b9c0ca', 60, 220]} sun={0.8} /><Cam p={[0, lerp(40, 41, k), lerp(26, 20, ease(k))]} l={[0, 39.5, 0]} fov={36} />
      <Baseplate color="#5d6e4e" /><Giant position={[0, 0, 0]} rotY={0} scale={7} o={o} expr={o > at('hungry') ? 'smug' : 'grin'} pose={idlePose(o, {headTilt: 0.08 * Math.sin(o / 300)})} /></>;
    case 'party': return <><Night party={1} o={o} /><Cam p={lerp3([0, 6, 20], [0, 5, 14], ease(k))} l={[0, 3.5, -2]} fov={46} /><Town sign="PARTY" /><Bunting z={-4} />
      {TOWN.map((lk, i) => <Avatar key={i} look={lk} position={[-7.5 + (i % 3) * 7.5, 0, -1 + Math.floor(i / 3) * 4]} rotY={(i - 2.5) * 0.15} pose={dance(o, i)} expr={i % 2 ? 'grin' : 'happy'} blink={blinkAt(o, i)} />)}</>;
    case 'rave': return <><Night party={1.4} o={o} /><Cam p={lerp3([12, WH + 6, R - 14], [8, WH + 5, R - 12], ease(k))} l={[0, WH + 3, R]} fov={48} /><Town /><Bunting z={R - 1} y={WH + 7} w={28} />
      {[0, 1, 2].map((i) => { const a = o / 400 + i * 2; return <pointLight key={i} position={[Math.cos(a) * 10, WH + 9, R - 4]} color={['#ff2d95', '#22d3ee', '#a3e635'][i]} intensity={160} distance={30} />; })}
      {TOWN.slice(0, 5).map((lk, i) => <Avatar key={i} look={lk} position={[-8 + i * 4, WH, R - 1]} rotY={Math.PI} pose={dance(o, i)} expr="grin" />)}
      <Label text="WALL MARIE" position={[0, WH + 9, R]} s={0.4} /></>;
    case 'karaoke': return <><Night party={1} o={o} /><Cam p={lerp3([0, 5.5, 11], [0, 5.6, 9], ease(k))} l={[0, 4.8, 0]} fov={42} /><Town /><Label text="WALL ROSIE KARAOKE" position={[0, 8.6, -2]} s={0.33} bg="#2b8a3e" />
      <mesh position={[0, 0.3, 0]} material={plastic('#5a3d7a')}><boxGeometry args={[8, 0.6, 5]} /></mesh>
      <Avatar look={TOWN[2]} position={[0, 0.6, 0]} pose={idlePose(o, {armR: 1.5, armL: 0.6 + 0.6 * Math.sin(o / 180), headTilt: -0.2})} expr="happy" blink={blinkAt(o, 1)}><Mic /></Avatar>
      <pointLight position={[0, 9, 4]} intensity={90} color="#ffd1f0" distance={20} /></>;
    case 'snacks': return <><Sky top="#0b1030" bottom="#2b2350" sun={0.45} /><Cam p={[5, WH + 6, R - 9]} l={[0, WH + 4, R + 4]} fov={48} /><Baseplate color="#2f5d2a" /><Ring />
      <Avatar look={GUARD} position={[0, WH, R]} rotY={Math.PI * 0.85} pose={idlePose(o, {armR: 1.6 + 0.3 * Math.sin(o / 150)})} expr="happy" blink={blinkAt(o, 5)}><Bread position={[0, -1.9, 0.6]} /></Avatar>
      <Giant position={[-3, -6, R + 16]} rotY={Math.PI} scale={5} o={o} expr="grin" pose={idlePose(o, {headTilt: -0.15})} />
      <pointLight position={[3, WH + 8, R - 4]} intensity={160} color="#ffd9a0" distance={40} /></>;
    case 'armen': return <CloseUp o={o} look={ARMEN} expr="happy" k={k} />;
    case 'mikaso': return <CloseUp o={o} look={MIKASO} expr="grin" k={k} />;
    case 'leevi': return <CloseUp o={o} look={LEEVI} expr="angry" dancing={false} k={k} />;
    case 'notme': return <><Night /><Cam p={lerp3([7, 5, 18], [4, 5.2, 12], ease(k))} l={[0, 4, 0]} fov={42} /><Town />
      <pointLight position={[0, 10, 2]} intensity={50} color="#9db7ff" distance={18} /><Avatar look={AREN} position={[0, 0, 0]} rotY={0.4} pose={idlePose(o, {headTilt: 0.2})} expr="smug" blink={blinkAt(o, 4)} /></>;
    case 'huss2': { const hs = W.filter((w) => /^huss/i.test(w.t) && w.at >= S.huss2 && w.at < S.day); let n = 0; hs.forEach((w, i) => { if (o >= w.at - 80) n = i; });
      if (n % 2 === 1) return <><Night /><Cam p={[-9, 14, 18]} l={[5, 8, 6]} fov={44} /><Town /><House position={[5, 0, 6]} w={8} d={6} h={6} wall="#cfd6e0" roof="#34495e" />
        <pointLight position={[5, 14, 9]} intensity={70} color="#a9c1ff" distance={25} />
        <Avatar look={AREN} position={[5, 7.6, 6]} rotY={-0.5} pose={idlePose(o, {armR: swingArm(o, S.huss2, S.day), lean: 0.1})} expr="angry"><Sword /></Avatar></>;
      return <ArenTrain o={o} from={S.huss2} to={S.day} cam={n / 3} />; }
    case 'day': { const sun = ease(k);
      return <><Sky top={sun < 0.5 ? '#2a3b8f' : '#ff9f68'} bottom={sun < 0.5 ? '#7fb3ff' : '#ffe0b3'} sun={0.9} /><Cam p={[0, 8, 30]} l={[0, 8, 0]} fov={46} /><Town night={false} />
        <mesh position={[lerp(-40, 40, sun), 10 + 30 * Math.sin(sun * Math.PI), -80]}><sphereGeometry args={[5, 20, 14]} /><meshBasicMaterial color="#ffd54a" toneMapped={false} /></mesh>
        <Avatar look={AREN} position={[0, 0, 8]} rotY={0.3} pose={idlePose(o, {armR: 1.7 + 1.3 * Math.sin(o / 150)})} expr="angry"><Sword /></Avatar></>; }
    case 'huss3': return <ArenTrain o={o} from={S.huss3} to={S.bigparty} cam={1} />;
    case 'bigparty': return <><Night party={1.5} o={o} /><Cam p={lerp3([0, 9, 26], [0, 8, 20], ease(k))} l={[0, 6, -2]} fov={50} /><Town /><Bunting z={-3} w={30} y={9} />
      <Label text="100 YEARS" position={[0, 12.6, -4]} s={0.5} /><Label text="OF PEACE" position={[0, 10.6, -4]} s={0.5} />
      {TOWN.concat(TOWN).map((lk, i) => <Avatar key={i} look={lk} position={[-12 + (i % 6) * 4.8, 0, 1 + Math.floor(i / 6) * 4]} pose={dance(o, i)} expr={i % 3 ? 'grin' : 'happy'} />)}
      <Firework o={o} t0={S.bigparty + 200} position={[-12, 26, -20]} color="#ff2d95" /><Firework o={o} t0={S.bigparty + 700} position={[12, 30, -22]} color="#22d3ee" /></>;
    case 'head': { const up = easeOut(prog(o, at('head') - 300, at('wall', 47000) + 200));
      return <><Night party={1.2} o={o} /><Cam p={[0, 8, 4]} l={[0, 20, R]} fov={50} /><Town />
        <Giant position={[0, lerp(-40, -8, up), R + 8]} rotY={Math.PI} scale={7} o={o} expr="grin" /><pointLight position={[0, WH + 10, R - 10]} intensity={200} color="#ffd9a0" distance={45} />
        {TOWN.slice(0, 4).map((lk, i) => <Avatar key={i} look={lk} position={[-6 + i * 4, 0, 16]} rotY={Math.PI} pose={dance(o, i)} expr="grin" />)}</>; }
    case 'stopped': { const scream = o > at('Everybody', 49000) - 100;
      return <><Night /><Cam p={scream ? [0, 7, -2] : [0, 5.5, 9]} l={scream ? [0, 4, 14] : [0, 5, 0]} fov={scream ? 54 : 40} /><Town />
        {scream ? TOWN.map((lk, i) => <Avatar key={i} look={lk} position={[-8 + i * 3.2, 0, 14 - ((o - at('Everybody', 49000)) / 1000) * 9]} rotY={Math.PI} pose={walkPose(o + i * 200, 2.2, {armL: 2.8, armR: 2.8})} expr="shock" />)
          : <Avatar look={TOWN[0]} position={[0, 0, 0]} pose={idlePose(o)} expr="shock" blink={false} />}</>; }
    case 'swords': { const draw = easeOut(prog(o, at('grabbed') - 100, at('swords') + 300));
      return <><Night /><Cam p={[2.2, 5.8, lerp(9, 7.2, ease(k))]} l={[0, 5.4, 0]} fov={40} /><Town /><pointLight position={[2, 8, 5]} intensity={55} color="#bfe6ff" distance={20} />
        <Avatar look={AREN} position={[0, 0, 0]} rotY={0.3} pose={idlePose(o, {armR: lerp(0.2, 1.6, draw), armROut: 0.3 * draw})} expr="angry" blink={blinkAt(o, 4)}><Sword glow={draw} /></Avatar></>; }
    case 'huss4': { const y = ease(k) * WH;
      return <><Night /><Cam p={[9, y + 4, R - 14]} l={[0, y + 3, R - 3]} fov={48} /><Town /><pointLight position={[4, y + 6, R - 8]} intensity={70} color="#bfe6ff" distance={25} />
        <Avatar look={AREN} position={[0, y, R - 3.2]} rotY={0} pose={{walk: o / 70, swing: 0.9, lean: -1.2}} expr="angry"><Sword glow={0.5} /></Avatar></>; }
    case 'swing': { const j = ease(k), glow = prog(o, at('swung') - 300, at('swung'));
      return <><Night /><Cam p={[16, lerp(WH + 4, WH + 14, j), R - 30]} l={[0, lerp(WH + 4, WH + 13, j), R]} fov={46} /><Ring />
        <Giant position={[0, -12, R + 8]} rotY={Math.PI} scale={7} o={o} expr="grin" /><pointLight position={[6, WH + 14, R - 12]} intensity={260} color="#ffd9a0" distance={50} />
        <Avatar look={AREN} position={[0, lerp(WH, WH + 14, j), R - 4 + j * 3]} pose={{armR: lerp(0.3, 3.0, j), armL: 0.8 * j, legSpread: 0.2 * j}} expr="angry"><Sword glow={glow} /></Avatar></>; }
    case 'almost': { const sw = ease(prog(o, S.almost + 100, at('Almost', 59000) + 250));
      return <><Night /><Cam p={[11 - sw * 2, WH + 9, R - 22]} l={[0, WH + 8, R + 4]} fov={42 - sw * 5} /><Ring />
        <Giant position={[sw * 2.5, -12, R + 8]} rotY={Math.PI} scale={7} o={o} expr="shock" /><pointLight position={[4, WH + 16, R - 10]} intensity={260} color="#ffd9a0" distance={50} />
        <Avatar look={AREN} position={[-1.8 + sw * 3, WH + 8, R - 2]} rotY={0.3} pose={{armR: lerp(3, 0.9, sw), armROut: 0.4 * sw, legSpread: 0.25, lean: -0.2 + 0.5 * sw}} expr="angry"><Sword glow={1} /></Avatar></>; }
    case 'got': { const fall = ease(prog(o, S.got + 200, S.armen2));
      return <><Night /><Cam p={[0, WH + 6, R - 34]} l={[0, WH + 8, R]} fov={52} /><Town />
        <pointLight position={[0, WH + 12, R - 14]} intensity={220} color="#ffd9a0" distance={50} /><group position={[0, -12, R + 8]} rotation={[-fall * 1.2, 0, 0]}><Giant position={[0, 0, 0]} rotY={Math.PI} scale={7} o={o} expr="cry" /></group>
        <Avatar look={AREN} position={[0, WH, R - 3]} rotY={Math.PI} pose={idlePose(o, {armR: 2.4})} expr="smug"><Sword glow={1 - fall} /></Avatar></>; }
    case 'armen2': return <CloseUp o={o} look={{...ARMEN, partyHat: undefined}} expr="shock" party={0} dancing={false} k={k} />;
    case 'truth': return <><Night /><Cam p={[2, 6, lerp(8, 6.6, ease(k))]} l={[0, 5.7, 0]} fov={38} /><Town /><pointLight position={[2, 8, 5]} intensity={45} color="#a9c1ff" distance={20} />
      <Avatar look={AREN} position={[0, 0, 0]} rotY={0.3} pose={idlePose(o)} expr="smug" blink={blinkAt(o, 4)} /></>;
    case 'partying': return <><Night /><Cam p={[1.6, 6.2, lerp(6.2, 5.2, ease(k))]} l={[0, 6, 0]} fov={36} /><Town /><pointLight position={[2, 8, 5]} intensity={45} color="#a9c1ff" distance={20} />
      <Avatar look={AREN} position={[0, 0, 0]} rotY={0.3} pose={idlePose(o, {headTilt: -0.1})} expr="smug" blink={false} /></>;
    case 'training': return <><Sky top="#1a2a6c" bottom="#7fb3ff" sun={0.7} /><Cam p={lerp3([0, 10, 24], [0, 8, 18], ease(k))} l={[0, 3, 0]} fov={48} /><Town night={false} />
      {[ARMEN, MIKASO, LEEVI, ...TOWN].map((lk, i) => { const lp = {...lk, partyHat: undefined}; const push = i % 3 === 1;
        return <Avatar key={i} look={lp} position={[-12 + (i % 5) * 6, push ? 0.9 + 0.4 * Math.abs(Math.sin(o / 200 + i)) : 0, -2 + Math.floor(i / 5) * 6]} rotY={push ? Math.PI / 2 : 0}
          pose={push ? {lean: 1.45, armL: 1.5, armR: 1.5} : idlePose(o, {armR: 1.7 + 1.3 * Math.sin(o / 170 + i)})} expr="angry">{!push && <Sword />}</Avatar>; })}</>;
    case 'giants': return <><Night party={1.3} o={o} /><Cam p={lerp3([0, 22, R + 120], [0, 21, R + 105], ease(k))} l={[0, 18, R + 10]} fov={58} /><Baseplate color="#2f4a2a" /><Ring />
      <hemisphereLight args={['#b9a6ff', '#20304a', 1.2]} />
      {[0, 1].map((i) => { const a = o / 600 + i * 2; return <pointLight key={i} position={[Math.cos(a) * 25, 30, R + 45]} color={i ? '#ff2d95' : '#22d3ee'} intensity={1500} distance={120} />; })}
      <Giant position={[-24, 0, R + 22]} rotY={0.2} scale={4.5} o={o} pose={dance(o, 0)} />
      <Giant look={GIANT2} position={[24, 0, R + 24]} rotY={-0.2} scale={4.5} o={o} pose={dance(o, 2)} expr="happy" />
      <Avatar look={{...GIANT, partyHat: '#ff2d95'}} scale={4} position={[0, 0, R + 40]} rotY={0} pose={dance(o, 1)} expr="happy" /></>;
    case 'end': return <ArenTrain o={o} from={S.end} to={S.stop} cam={0.5} />;
  }
  return null;
};

// ---- one word at a time (reference style); clears in pauses
const OneWord = ({o}: {o: number}) => {
  let i = -1; W.forEach((w, j) => { if (o >= w.at - 30) i = j; });
  if (i < 0) return null;
  const w = W[i]; if (o > w.end + 450 && (i === W.length - 1 || W[i + 1].at - w.end > 450)) return null;
  const clean = w.t.replace(/[.,!?"]/g, ''), huss = /^huss$/i.test(clean), k = clamp01((o - w.at + 30) / 90);
  const word = huss ? 'HUSS!' : clean === 'partying' && o > S.partying && o < S.training ? 'partying 🥀' : clean;
  return <div style={{position: 'absolute', left: 40, right: 40, top: 1330, textAlign: 'center'}}>
    <span style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: huss ? 104 : 82, color: '#fff', display: 'inline-block', transform: `scale(${0.8 + 0.2 * easeOut(k)})`,
      WebkitTextStroke: '12px #000', paintOrder: 'stroke fill', textShadow: '0 7px 0 rgba(0,0,0,.5)'}}>{word}</span>
  </div>;
};

const fx: [string, number, number][] = [
  ['whoosh', S.walls3 - 60, 0.3], ['meme-impact', at('Giants', 12500), 0.45], ['crowd-cheer', S.party + 100, 0.2], ['crowd-cheer', S.bigparty, 0.25],
  ['record-scratch', at('stopped') - 80, 0.5], ['meme-impact', at('head') + 200, 0.5], ['anime-wow', at('swung') - 150, 0.45], ['heartbeat-loud', S.almost, 0.4],
  ['meme-impact', S.got, 0.6], ['huh-cat', at('good'), 0.35], ['meme-violin', at('partying', 66000) - 100, 0.35], ['meme-tada', S.giants + 900, 0.3], ['fast-whoosh', S.huss4, 0.3],
];
const musicVol = (ms: number) => { const voice = W.some((w) => ms >= w.at - 150 && ms <= w.end + 200);
  const cut = ms > at('stopped') && ms < S.huss4 ? 0 : 1; return (voice ? 0.09 : 0.17) * cut * Math.min(1, ms / 400, (S.stop - ms) / 700); };

export const TitanShort = () => {
  const f = useCurrentFrame(), o = (f / FPS) * 1000;
  let id: K = 'town'; for (const k of ORDER) if (o >= S[k]) id = k;
  const flash = Math.max(0, 1 - (o - S[id]) / 140) * (id !== 'town' ? 1 : 0) + (id === 'got' ? Math.max(0, 1 - (o - S.got) / 400) * 1.5 : 0);
  const glow = id === 'swing' ? clamp01(prog(o, at('swung') - 300, at('swung'))) : 0;
  const slow = id === 'almost' ? 1 : 0;
  return <AbsoluteFill style={{background: '#000'}}>
    <ThreeCanvas width={1080} height={1920} shadows gl={{antialias: true}}><Shot id={id} o={o} /></ThreeCanvas>
    <AbsoluteFill style={{background: '#fff', opacity: Math.min(1, flash * 0.4)}} />
    <AbsoluteFill style={{background: 'radial-gradient(circle, rgba(120,200,255,0) 30%, rgba(120,200,255,.55) 100%)', opacity: glow}} />
    <AbsoluteFill style={{boxShadow: `inset 0 0 300px rgba(0,0,0,${0.75 * slow})`}} />
    <OneWord o={o} />
    <Sequence from={Math.round((OFF / 1000) * FPS)}><Audio src={staticFile('blocky/vo_titan.wav')} /></Sequence>
    <Audio src={staticFile('blocky/Fluffing_a_Duck.mp3')} volume={(fr) => musicVol((fr / FPS) * 1000)} />
    {fx.map(([file, t, v], i) => <Sequence key={i} from={Math.max(0, Math.round((t / 1000) * FPS))}><Audio src={staticFile(`blocky/sfx/${file}.mp3`)} volume={v} /></Sequence>)}
  </AbsoluteFill>;
};
