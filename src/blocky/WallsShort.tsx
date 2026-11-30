// Blocky story #4 — "In this town, we're surrounded by giant walls." (anime-trope premise, original story; 1080x1920, 30 fps, ~31 s)
// Meme nods: "huss huss huss" (training while everyone parties), "while they're out partying btw", "ahh almost almost".
// Caption style from the user's reference Short: small, centered, mixed case with the keyword in CAPS.
import React from 'react';
import {loadFont} from '@remotion/fonts';
import {ThreeCanvas} from '@remotion/three';
import {AbsoluteFill, staticFile, useCurrentFrame} from 'remotion';
import {Avatar, Baseplate, Cam, House, Road, Sky, Soundtrack, Tree, blinkAt, chunks, clamp01, ease, easeOut, idlePose, lerp, lerp3, loadWords, plastic, pop, prog, walkPose, wordAt,
  type Look, type V3} from './kit';
import raw from './vo_walls.words.json';

loadFont({family: 'Montserrat', url: staticFile('Montserrat-Black.woff2'), weight: '800'});
const OFF = 300;
const W = loadWords(raw, OFF);
const at = (w: string, n = 0) => wordAt(W, w, n);
export const WALLS_MS = at('training.') + 1500;
const S = {hook: 0, outside: at('Outside?'), party: at('Every'), kai: at('Except'), btw: at('While'), crack: at('Then'), hand: at('A'), jump: at('Kai', 1),
  almost: at('Ahh.'), wave: at('The', 1), party2: at('Now'), end: at('And', 1), stop: WALLS_MS};
const ORDER = ['hook', 'outside', 'party', 'kai', 'btw', 'crack', 'hand', 'jump', 'almost', 'wave', 'party2', 'end'] as const;
const C = chunks(W);

// ---- cast (all original)
const KAI: Look = {shirt: '#1f2a44', pants: '#111827', hair: 'spiky', hairColor: '#1b1b1b', shoes: '#e5e7eb'};
const TOWN: Look[] = [{shirt: '#e74c3c', pants: '#2c3e50', hair: 'bun', hairColor: '#222'}, {shirt: '#2980b9', pants: '#7f8c8d', hair: 'cap', capColor: '#f1c40f'},
  {shirt: '#f1c40f', pants: '#34495e', hair: 'long', hairColor: '#e67e22', skin: '#c68642'}, {shirt: '#ecf0f1', pants: '#2d3436', hair: 'short', hairColor: '#111', skin: '#8d5524'},
  {shirt: '#9b59b6', pants: '#2c3e50', hair: 'long', hairColor: '#111'}, {shirt: '#16a085', pants: '#34495e', hair: 'short', hairColor: '#7b4a12'}];
const GIANT: Look = {skin: '#d9a07a', shirt: '#8b5e3c', pants: '#5a3b24', hair: 'none', shoes: '#4a3020'};
const GIANT2: Look = {skin: '#c98a6a', shirt: '#6d6d4e', pants: '#4b4b35', hair: 'short', hairColor: '#3a2a1a', shoes: '#333'};

// ---- props
const R = 46, WH = 20; // wall radius / height
const stone = plastic('#9c958a', 0.95), stoneDark = plastic('#7d776d', 0.95);
const Walls = ({crack = 0}: {crack?: number}) => <group>
  {Array.from({length: 56}, (_, i) => { const a = (i / 56) * Math.PI * 2;
    return <group key={i} position={[Math.sin(a) * R, 0, Math.cos(a) * R]} rotation={[0, a, 0]}>
      <mesh position={[0, WH / 2, 0]} material={i % 2 ? stone : stoneDark} castShadow receiveShadow><boxGeometry args={[(2 * Math.PI * R) / 56 + 0.3, WH, 4]} /></mesh>
      <mesh position={[0, WH + 0.8, 1.4]} material={stoneDark}><boxGeometry args={[2, 1.6, 1.2]} /></mesh>
    </group>; })}
  {crack > 0 && <Cracks k={crack} />}
</group>;
/** crack lines on the inside face of the wall at angle 0 (facing -z toward the town centre) */
const Cracks = ({k}: {k: number}) => {
  const segs: [number, number, number, number][] = [[0, 2, 1.5, 6], [1.5, 6, -1, 10], [-1, 10, 1, 14], [1, 14, -0.5, 18], [1.5, 6, 4, 8], [-1, 10, -4, 11.5], [1, 14, 3.5, 16]];
  const m = plastic('#1a1a1a', 1);
  return <group position={[0, 0, R - 2.05]}>
    {segs.map(([x1, y1, x2, y2], i) => { const t = clamp01(k * segs.length - i); if (t <= 0) return null;
      const dx = (x2 - x1) * t, dy = (y2 - y1) * t, len = Math.hypot(dx, dy);
      return <mesh key={i} position={[x1 + dx / 2, y1 + dy / 2, -0.05]} rotation={[0, 0, Math.atan2(dy, dx)]} material={m}><boxGeometry args={[len, 0.32, 0.1]} /></mesh>; })}
  </group>;
};
/** a giant's hand/forearm (block style), hanging over the wall top */
const Hand = ({position, rot = 0, open = 1, wave = 0}: {position: V3; rot?: number; open?: number; wave?: number}) => {
  const sk = plastic('#d9a07a');
  return <group position={position} rotation={[rot, 0, wave]}>
    <mesh position={[0, 6, 0]} material={sk} castShadow><boxGeometry args={[4.5, 12, 4.5]} /></mesh>
    <mesh position={[0, -1.5, 0]} material={sk} castShadow><boxGeometry args={[5.5, 4, 3]} /></mesh>
    {[-2, -0.7, 0.7, 2].map((x, i) => <mesh key={i} position={[x, -4.2 - open * 0.6, 0]} rotation={[open * 0.2, 0, 0]} material={sk} castShadow><boxGeometry args={[1.1, 3 + open * 0.8, 1.2]} /></mesh>)}
    <mesh position={[3.2, -1, 0.5]} rotation={[0, 0, -0.5 * open]} material={sk}><boxGeometry args={[1.2, 3, 1.2]} /></mesh>
  </group>;
};
const Sword = ({glow = 0}: {glow?: number}) => <group position={[0, -1.75, 0.2]} rotation={[Math.PI / 2, 0, 0]}>
  <mesh position={[0, 0.1, 0]} material={plastic('#3b2a1a')}><boxGeometry args={[0.28, 0.8, 0.28]} /></mesh>
  <mesh position={[0, 0.55, 0]} material={plastic('#c9a227')}><boxGeometry args={[1.1, 0.18, 0.3]} /></mesh>
  <mesh position={[0, 2.7, 0]}><boxGeometry args={[0.36, 4.2, 0.1]} /><meshStandardMaterial color="#dfe6ee" metalness={0.8} roughness={0.2} emissive="#7fd3ff" emissiveIntensity={glow * 2.5} /></mesh>
</group>;
const Ball = ({position}: {position: V3}) => <mesh position={position} castShadow><sphereGeometry args={[0.55, 20, 16]} /><meshStandardMaterial color="#e8731f" roughness={0.6} /></mesh>;
const Night = ({party = 0, o = 0}: {party?: number; o?: number}) => <>
  <Sky top="#070b24" bottom="#2b2350" sun={0.32} />
  {party > 0 && [0, 1, 2, 3].map((i) => { const a = o / 600 + i * 1.57;
    return <pointLight key={i} position={[Math.cos(a) * 8, 7, Math.sin(a) * 8 - 2]} color={['#ff2d95', '#22d3ee', '#a3e635', '#facc15'][i]} intensity={60 * party} distance={30} />; })}
</>;
const Town = ({night = false}: {night?: boolean}) => <>
  <Baseplate color={night ? '#2f5d2a' : '#4caf3c'} />
  <Road z={8} len={2 * R} />
  <House position={[-16, 0, -6]} wall="#f6e7c8" roof="#c0392b" />
  <House position={[0, 0, -10]} wall="#dfe9f5" roof="#2c3e50" w={13} sign={night ? 'PARTY' : undefined} signColor="#d6336c" />
  <House position={[16, 0, -6]} wall="#f9d9c6" roof="#16a085" />
  <House position={[-26, 0, 20]} wall="#e8dcc0" roof="#8e44ad" rotY={1.2} />
  <House position={[26, 0, 20]} wall="#dfe6c8" roof="#d35400" rotY={-1.2} />
  <Tree position={[-30, 0, -2]} /><Tree position={[30, 0, -3]} s={1.15} /><Tree position={[8, 0, -1]} s={0.8} />
</>;
const dance = (o: number, i: number) => idlePose(o, {armL: 2.6 + 0.5 * Math.sin(o / 140 + i), armR: 2.6 + 0.5 * Math.sin(o / 140 + i + 2), bob: Math.abs(Math.sin(o / 160 + i)) * 0.5, headTilt: 0.2 * Math.sin(o / 200 + i)});
/** dribbling: ball bounces in front of the right hand; arm pumps with it */
const dribble = (o: number, rate = 260) => { const ph = (o % (rate * 2)) / (rate * 2); const h = Math.abs(Math.cos(ph * Math.PI)); return {h, arm: 0.5 + 0.5 * h}; };

// ---- shots
const Hook = ({o}: {o: number}) => { const t = prog(o, 0, S.outside);
  return <><Sky /><Cam p={lerp3([0, 95, 120], [0, 40, 70], ease(t))} l={[0, 5, 0]} fov={48} /><Town /><Walls />
    {TOWN.slice(0, 4).map((lk, i) => <Avatar key={i} look={lk} position={[-10 + i * 6 + ((o / 300) % 4), 0, 6 + (i % 2) * 3]} rotY={Math.PI / 2} pose={walkPose(o + i * 300)} expr="smile" />)}
  </>; };
const Outside = ({o}: {o: number}) => { const t = prog(o, S.outside, S.party);
  return <><Sky top="#7a8aa0" bottom="#d8dde3" fog={['#c9cfd6', 40, 170]} sun={0.8} />
    <Cam p={lerp3([0, WH + 9, R - 14], [0, WH + 7, R - 6], ease(t))} l={[0, 24, R + 80]} fov={56} /><Baseplate color="#6b7d5a" /><Walls />
    <Avatar look={KAI} position={[2, WH, R + 1]} rotY={Math.PI} pose={idlePose(o)} />
    <Avatar look={GIANT} scale={7} position={[-18 + o * 0.0, 0, R + 70]} rotY={Math.PI + 0.3} pose={walkPose(o, 0.25)} expr="grin" blink={blinkAt(o, 1)} />
    <Avatar look={GIANT2} scale={6} position={[26, 0, R + 95]} rotY={Math.PI - 0.4} pose={walkPose(o + 500, 0.22)} expr="smug" blink={blinkAt(o, 3)} />
  </>; };
const Party = ({o}: {o: number}) => { const t = prog(o, S.party, S.kai);
  return <><Night party={1} o={o} /><Cam p={lerp3([0, 6, 20], [0, 5, 14], ease(t))} l={[0, 3.5, -2]} fov={46} /><Town night /><Walls />
    {TOWN.map((lk, i) => <Avatar key={i} look={lk} position={[-7.5 + (i % 3) * 7.5, 0, -1 + Math.floor(i / 3) * 4]} rotY={(i - 2.5) * 0.15} pose={dance(o, i)} expr={i % 2 ? 'grin' : 'happy'} blink={blinkAt(o, i)} />)}
  </>; };
const KaiShot = ({o}: {o: number}) => {
  const h = [at('Huss.'), at('Huss.', 1), at('Huss.', 2)]; const punch = h.reduce((a, x) => a + Math.max(0, 1 - Math.abs(o - x - 120) / 260), 0);
  const d = dribble(o), rec = easeOut(prog(o, S.kai, S.kai + 500));
  return <><Night /><Cam p={[lerp(8, 3.2, rec), 5.2, lerp(16, 9.5, rec) - punch * 2.2]} l={[0, 4, 0]} fov={40 - punch * 4} /><Town night /><Walls />
    <pointLight position={[3, 8, 5]} intensity={40} color="#9db7ff" distance={25} />
    <Avatar look={KAI} name="Kai" position={[0, 0, 0]} rotY={0.3} pose={idlePose(o, {armR: d.arm, lean: 0.12, bob: 0.05 * Math.sin(o / 130)})} expr="angry" blink={blinkAt(o, 4)} />
    <Ball position={[1.7, 0.6 + 2.6 * d.h, 1.2]} />
  </>; };
const Btw = ({o}: {o: number}) => { const sw = Math.sin(o / 190);
  return <><Night party={0.7} o={o} /><Cam p={lerp3([-3, 4.5, 11], [-2, 4.2, 9], ease(prog(o, S.btw, S.crack)))} l={[0, 3.8, -6]} fov={44} /><Town night /><Walls />
    <pointLight position={[-2, 7, 6]} intensity={35} color="#9db7ff" distance={20} />
    <Avatar look={KAI} name="Kai" position={[-1.5, 0, 3]} rotY={0.5} pose={idlePose(o, {armR: 1.4 + 1.1 * sw, lean: 0.1})} expr="angry" blink={blinkAt(o, 4)}><Sword /></Avatar>
    {TOWN.slice(0, 4).map((lk, i) => <Avatar key={i} look={lk} position={[-4 + i * 4, 0, -5]} pose={dance(o, i)} expr="grin" />)}
  </>; };
const Crack = ({o}: {o: number}) => { const k = ease(prog(o, at('cracks.') - 150, at('cracks.') + 700)), shake = k > 0 && k < 1 ? 0.35 : 0;
  return <><Night /><Cam p={[Math.sin(o / 23) * shake, 9 + Math.cos(o / 19) * shake, R - 26]} l={[0, 10, R]} fov={50} /><Town night /><Walls crack={k} />
    <pointLight position={[0, 10, R - 15]} intensity={260} color="#ffd9a0" distance={40} />
  </>; };
const HandShot = ({o}: {o: number}) => { const k = easeOut(prog(o, S.hand, S.hand + 1200));
  return <><Night /><Cam p={[0, 7, R - 32]} l={[0, 15, R]} fov={52} /><Town night /><Walls crack={1} />
    <pointLight position={[0, 12, R - 18]} intensity={80} color="#ffd9a0" distance={45} />
    <Hand position={[0, lerp(WH + 14, WH + 2, k), R - 6]} rot={-0.35} open={k} />
    {TOWN.slice(0, 5).map((lk, i) => <Avatar key={i} look={lk} position={[-8 + i * 4 + lerp(0, (i - 2) * 3, k), 0, R - 22 - k * 8]} rotY={Math.PI} pose={walkPose(o + i * 200, 1.6)} expr="shock" />)}
  </>; };
const Jump = ({o}: {o: number}) => { const t = prog(o, S.jump, S.almost), j = ease(prog(o, at('jumps') - 100, S.almost)), glow = prog(o, at('swings.') - 300, at('swings.'));
  return <><Night /><Cam p={[16, lerp(6, 16, j), R - 38]} l={[0, lerp(5, 17, j), R - 10]} fov={46} /><Town night /><Walls crack={1} />
    <pointLight position={[0, 14, R - 16]} intensity={80} color="#ffd9a0" distance={45} />
    <Hand position={[0, WH + 2, R - 6]} rot={-0.35} />
    <Avatar look={KAI} name="Kai" position={[0, lerp(0, 17, j), R - 14 + j * 4]} pose={{armR: lerp(0.3, 3.0, t), armL: 0.8 * j, legSpread: 0.15 * j, lean: -0.2 * j}} expr="angry" blink={blinkAt(o, 4)}><Sword glow={glow} /></Avatar>
  </>; };
const Almost = ({o}: {o: number}) => {
  const sw = ease(prog(o, S.almost + 100, at('Almost!') + 300)), fall = ease(prog(o, at('He'), S.wave));
  return <><Night /><Cam p={[15 - sw * 3, 19, R - 32]} l={[0, 19, R - 8]} fov={40 - sw * 6} /><Walls crack={1} />
    <pointLight position={[2, 22, R - 12]} intensity={70} color="#bfe6ff" distance={30} />
    <Hand position={[0.6, WH + 2, R - 6]} rot={-0.35} />
    <Avatar look={KAI} name="Kai" position={[-1.5 + sw * 1.2, lerp(17, 4, fall), R - 10]} rotY={0.3} pose={{armR: lerp(3.0, 0.9, sw), armROut: 0.4 * sw, legSpread: 0.2, lean: lerp(-0.2, 0.4, sw)}} expr={fall > 0.2 ? 'shock' : 'angry'} blink={blinkAt(o, 4)}>
      <Sword glow={1 - fall} /></Avatar>
  </>; };
const Wave = ({o}: {o: number}) => { const up = easeOut(prog(o, S.wave, S.wave + 700));
  return <><Night /><Cam p={[0, 8, R - 30]} l={[0, 22, R]} fov={50} /><Town night /><Walls crack={1} />
    <pointLight position={[0, 20, R - 14]} intensity={90} color="#ffe2b0" distance={50} />
    <Avatar look={GIANT} scale={6.5} position={[0, lerp(-30, -4, up), R + 9]} rotY={Math.PI} pose={{armR: 2.9, armROut: 0.4 * Math.sin(o / 160)}} expr="happy" blink={blinkAt(o, 1)} />
    <Avatar look={KAI} name="Kai" position={[3, 0, R - 18]} rotY={Math.PI} pose={idlePose(o, {headTilt: -0.4})} expr="shock" blink={blinkAt(o, 4)} />
  </>; };
const Party2 = ({o}: {o: number}) => <><Night party={1.3} o={o} /><Cam p={lerp3([0, 22, R + 120], [0, 21, R + 105], ease(prog(o, S.party2, S.end)))} l={[0, 18, R + 10]} fov={58} /><Baseplate color="#2f4a2a" /><Walls crack={1} />
  <hemisphereLight args={['#b9a6ff', '#20304a', 1.2]} />
  {[0, 1].map((i) => { const a = o / 600 + i * 2; return <pointLight key={i} position={[Math.cos(a) * 25, 30, R + 45]} color={i ? '#ff2d95' : '#22d3ee'} intensity={1500} distance={120} />; })}
  <Avatar look={GIANT} scale={4.5} position={[-24, 0, R + 22]} rotY={0.2} pose={dance(o, 0)} expr="grin" />
  <Avatar look={GIANT2} scale={4.5} position={[24, 0, R + 24]} rotY={-0.2} pose={dance(o, 2)} expr="happy" />
  {TOWN.slice(0, 5).map((lk, i) => <Avatar key={i} look={lk} position={[-8 + i * 4, WH, R + 1]} rotY={0} pose={dance(o, i)} expr="grin" />)}
</>;
const End = ({o}: {o: number}) => { const d = dribble(o, 300);
  return <><Night party={0.6} o={o} /><Cam p={lerp3([4, 5, 12], [3, 5, 10], ease(prog(o, S.end, S.stop)))} l={[0, 4, 0]} fov={42} /><Town night /><Walls crack={1} />
    <pointLight position={[3, 8, 5]} intensity={40} color="#9db7ff" distance={25} />
    <Avatar look={KAI} name="Kai" position={[0, 0, 0]} rotY={0.3} pose={idlePose(o, {armR: d.arm, lean: 0.12})} expr="smug" blink={blinkAt(o, 4)} />
    <Ball position={[1.7, 0.6 + 2.6 * d.h, 1.2]} />
    {TOWN.slice(0, 3).map((lk, i) => <Avatar key={i} look={lk} position={[-6 + i * 4, 0, -7]} pose={dance(o, i)} expr="grin" />)}
  </>; };

// ---- captions: reference style (small, centered, mixed case, keyword in CAPS)
const KEY = /^(walls|giants|partying|except|kai|huss|btw|cracks|hand|sword|almost|misses|waves|party|training)$/i;
const RefCaptions = ({o}: {o: number}) => {
  let c = -1; C.forEach((x, i) => { if (o >= x.a - 40) c = i; });
  if (c < 0) return null;
  const ch = C[c], k = clamp01((o - ch.a) / 120);
  return <div style={{position: 'absolute', left: 60, right: 60, top: 1250, textAlign: 'center', transform: `scale(${0.88 + 0.12 * easeOut(k)})`, lineHeight: 1.1}}>
    {ch.w.map((w, i) => { const clean = w.t.replace(/[.,!?']/g, ''), key = KEY.test(clean);
      const shown = (key ? w.t.toUpperCase() : w.t.toLowerCase()).replace(/^btw/i, 'BTW 🥀');
      return <span key={i} style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: key ? 78 : 66, color: key ? '#FFE135' : '#fff', margin: '0 10px', display: 'inline-block',
        WebkitTextStroke: '10px #000', paintOrder: 'stroke fill', textShadow: '0 6px 0 rgba(0,0,0,.5)', opacity: o >= w.at - 60 ? 1 : 0}}>{shown}</span>; })}
  </div>;
};

export const WallsShort = () => {
  const f = useCurrentFrame(), o = (f / 30) * 1000;
  let id: (typeof ORDER)[number] = 'hook'; for (const k of ORDER) if (o >= S[k]) id = k;
  const i = ORDER.indexOf(id);
  const flash = Math.max(0, 1 - (o - S[id]) / 140) * (i > 0 ? 1 : 0);
  const slowmo = id === 'almost' ? 0.25 * Math.min(1, (o - S.almost) / 200) * (1 - prog(o, at('He'), S.wave)) : 0;
  const glow = pop(prog(o, at('swings.') - 200, at('swings.') + 400)) * (id === 'jump' ? 1 : 0);
  return <AbsoluteFill style={{background: '#000'}}>
    <ThreeCanvas width={1080} height={1920} shadows gl={{antialias: true}}>
      {id === 'hook' && <Hook o={o} />}
      {id === 'outside' && <Outside o={o} />}
      {id === 'party' && <Party o={o} />}
      {id === 'kai' && <KaiShot o={o} />}
      {id === 'btw' && <Btw o={o} />}
      {id === 'crack' && <Crack o={o} />}
      {id === 'hand' && <HandShot o={o} />}
      {id === 'jump' && <Jump o={o} />}
      {id === 'almost' && <Almost o={o} />}
      {id === 'wave' && <Wave o={o} />}
      {id === 'party2' && <Party2 o={o} />}
      {id === 'end' && <End o={o} />}
    </ThreeCanvas>
    <AbsoluteFill style={{background: '#fff', opacity: flash * 0.4}} />
    <AbsoluteFill style={{background: 'radial-gradient(circle, rgba(120,200,255,0) 30%, rgba(120,200,255,.55) 100%)', opacity: glow}} />
    <AbsoluteFill style={{boxShadow: `inset 0 0 260px rgba(0,0,0,${slowmo * 3})`}} />
    <RefCaptions o={o} />
    <Soundtrack vo="blocky/vo_walls.wav" off={OFF} W={W} total={S.stop} music="blocky/Sneaky_Snitch.mp3" musicFrom={0} musicVol={0.18} fx={[
      ['whoosh', S.outside - 60, 0.4], ['meme-impact', at('Giants.'), 0.45], ['crowd-cheer', S.party + 100, 0.22], ['record-scratch', at('Except'), 0.45],
      ['fast-whoosh', at('Huss.'), 0.25], ['fast-whoosh', at('Huss.', 1), 0.25], ['fast-whoosh', at('Huss.', 2), 0.25],
      ['meme-impact', at('cracks.'), 0.6], ['cinematic-suspense-riser', S.hand, 0.3], ['anime-wow', at('swings.') - 150, 0.45],
      ['heartbeat-loud', S.almost, 0.4], ['fahhh', at('misses.'), 0.45], ['huh-cat', at('waves.'), 0.4], ['meme-tada', S.party2 + 100, 0.35], ['ding-2', at('training.'), 0.3]]} />
  </AbsoluteFill>;
};
