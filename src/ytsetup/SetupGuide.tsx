// 1-minute narrated walkthrough: getting the three YouTube API keys (YT_CLIENT_ID / YT_CLIENT_SECRET /
// YT_REFRESH_TOKEN) for scripts/yt_upload.py. Mock UI screens + a cursor that clicks each target in order.
import React from 'react';
import {AbsoluteFill, Audio, Easing, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {SANS} from '../mgFonts';
import VO from '../ytsetup_vo.json';

const MONO = 'Space Mono';
loadFont({family: MONO, url: staticFile('fonts/space-mono-700-normal.woff2'), weight: '700'});

export const FPS = 30;
const PAD_IN = 0.25; // s before VO starts in each scene
const PAD_OUT = 0.55; // s after VO ends
const C = {bg: '#0e1424', card: '#ffffff', ink: '#1f2430', sub: '#5f6878', line: '#dadce0', blue: '#1a73e8', red: '#d93025', green: '#188038', yellow: '#fbbc04', accent: '#ff3b5c'};

type El =
  | {k: 'h'; text: string}
  | {k: 'text'; text: string}
  | {k: 'btn'; text: string; primary?: boolean; target?: boolean}
  | {k: 'field'; label: string; value: string; target?: boolean; secret?: boolean}
  | {k: 'radio'; opts: string[]; sel: number; target?: boolean}
  | {k: 'check'; text: string; target?: boolean}
  | {k: 'warn'; text: string; red?: boolean}
  | {k: 'copy'; label: string; value: string; target?: boolean};

type Scene = {step: number; title: string; url: string; els: El[]; type?: string; tip?: string; gear?: boolean};

const SCENES: Scene[] = [
  {step: 0, title: '', url: '', els: []},
  {step: 1, title: 'Create a project', url: 'console.cloud.google.com', type: 'console.cloud.google.com', els: [
    {k: 'h', text: 'Google Cloud'},
    {k: 'btn', text: 'Select a project  ▾', target: true},
    {k: 'btn', text: 'NEW PROJECT', target: true},
    {k: 'field', label: 'Project name', value: 'Inside the Impossible uploader', target: true},
    {k: 'btn', text: 'CREATE', primary: true, target: true},
  ]},
  {step: 2, title: 'Turn on the YouTube API', url: 'console.cloud.google.com/apis/library', type: 'YouTube Data API v3', els: [
    {k: 'h', text: 'API Library'},
    {k: 'field', label: 'Search', value: 'YouTube Data API v3', target: true},
    {k: 'text', text: '▶  YouTube Data API v3  ·  Google'},
    {k: 'btn', text: 'ENABLE', primary: true, target: true},
  ]},
  {step: 3, title: 'Consent screen', url: 'console.cloud.google.com/auth/overview', tip: 'Menu: APIs & Services → OAuth consent screen', els: [
    {k: 'h', text: 'OAuth consent screen'},
    {k: 'radio', opts: ['Internal', 'External'], sel: 1, target: true},
    {k: 'field', label: 'App name', value: 'Inside the Impossible', target: true},
    {k: 'field', label: 'User support email', value: 'your email', target: true},
    {k: 'btn', text: 'SAVE AND CONTINUE', primary: true, target: true},
  ]},
  {step: 3, title: 'Test user + PUBLISH', url: 'console.cloud.google.com/auth/audience', els: [
    {k: 'h', text: 'Audience'},
    {k: 'btn', text: '+ ADD USERS  (your email)', target: true},
    {k: 'text', text: 'Publishing status:  Testing'},
    {k: 'btn', text: 'PUBLISH APP', primary: true, target: true},
    {k: 'warn', text: "DON'T SKIP: in Testing the key dies after 7 days", red: true},
  ]},
  {step: 4, title: 'Create the client', url: 'console.cloud.google.com/apis/credentials', type: 'https://developers.google.com/oauthplayground', els: [
    {k: 'btn', text: '+ CREATE CREDENTIALS → OAuth client ID', target: true},
    {k: 'field', label: 'Application type', value: 'Web application  ▾', target: true},
    {k: 'field', label: 'Authorized redirect URIs  → + ADD URI', value: 'https://developers.google.com/oauthplayground', target: true},
    {k: 'btn', text: 'CREATE', primary: true, target: true},
  ]},
  {step: 4, title: 'Copy 2 keys', url: 'console.cloud.google.com/apis/credentials', tip: 'Keep them private: never paste keys in chat', els: [
    {k: 'h', text: 'OAuth client created'},
    {k: 'copy', label: 'Client ID', value: '1234-abcd….apps.googleusercontent.com', target: true},
    {k: 'copy', label: 'Client secret', value: 'GOCSPX-••••••••••••', target: true},
  ]},
  {step: 5, title: 'OAuth Playground', url: 'developers.google.com/oauthplayground', type: 'developers.google.com/oauthplayground', gear: true, els: [
    {k: 'h', text: 'OAuth 2.0 configuration'},
    {k: 'check', text: 'Use your own OAuth credentials', target: true},
    {k: 'field', label: 'OAuth Client ID', value: 'paste Client ID', target: true},
    {k: 'field', label: 'OAuth Client secret', value: 'paste Client secret', target: true},
  ]},
  {step: 5, title: 'Authorize upload', url: 'developers.google.com/oauthplayground', type: 'https://www.googleapis.com/auth/youtube.upload', els: [
    {k: 'field', label: 'Input your own scopes', value: 'https://www.googleapis.com/auth/youtube.upload', target: true},
    {k: 'btn', text: 'Authorize APIs', primary: true, target: true},
    {k: 'warn', text: "\"Google hasn't verified this app\" → Advanced → Go to app"},
    {k: 'btn', text: 'Continue', target: true},
  ]},
  {step: 5, title: 'Copy the Refresh token', url: 'developers.google.com/oauthplayground', els: [
    {k: 'btn', text: 'Exchange authorization code for tokens', primary: true, target: true},
    {k: 'copy', label: 'Refresh token', value: '1//0g••••••••••••••••', target: true},
    {k: 'text', text: '(ignore the Access token: it expires in 1 hour)'},
  ]},
  {step: 6, title: 'Save in Claude', url: 'claude.ai/code  ·  this session', tip: 'Session title bar → environment “Default” → Edit', els: [
    {k: 'btn', text: 'Default  ▾   →   Edit', target: true},
    {k: 'h', text: 'Environment variables'},
    {k: 'field', label: '.env format, one per line', value: 'YT_CLIENT_ID=…\nYT_CLIENT_SECRET=…\nYT_REFRESH_TOKEN=…', target: true},
    {k: 'btn', text: 'Save changes', primary: true, target: true},
  ]},
];

const sceneDur = (i: number) => PAD_IN + (VO as number[])[i] + PAD_OUT + (i === SCENES.length - 1 ? 1.6 : 0);
export const SETUP_S = SCENES.reduce((a, _, i) => a + sceneDur(i), 0);

// ---- layout ----
const BX = 50, BY = 330, BW = 980, PADX = 48, BODY_Y = BY + 120 + 40;
const H: Record<El['k'], number> = {h: 70, text: 60, btn: 96, field: 150, radio: 110, check: 80, warn: 110, copy: 150};
const fieldExtra = (e: El) => (e.k === 'field' ? (e.value.split('\n').length - 1) * 56 : 0);
const btnW = (t: string) => Math.min(BW - 2 * PADX, 60 + t.length * 23);
function layout(els: El[]) {
  let y = BODY_Y;
  return els.map((e) => {
    const h = H[e.k] + fieldExtra(e);
    const r = {y, h};
    y += h + 30;
    return r;
  });
}
function targetPoint(e: El, r: {y: number; h: number}): [number, number] {
  const x0 = BX + PADX;
  if (e.k === 'btn') return [x0 + btnW(e.text) * 0.55, r.y + r.h / 2];
  if (e.k === 'radio') return [x0 + 360, r.y + 70];
  if (e.k === 'check') return [x0 + 26, r.y + 40];
  if (e.k === 'copy') return [BX + BW - PADX - 50, r.y + 100];
  if (e.k === 'field') return [x0 + 300, r.y + 60 + (r.h - 50) / 2];
  return [x0 + 200, r.y + r.h / 2];
}

const Cursor: React.FC<{x: number; y: number; press: number}> = ({x, y, press}) => (
  <div style={{position: 'absolute', left: x, top: y, transform: `scale(${1 - press * 0.15})`, transformOrigin: '0 0', zIndex: 50}}>
    {press > 0 && <div style={{position: 'absolute', left: -50, top: -50, width: 100, height: 100, borderRadius: 50, border: `6px solid ${C.accent}`, opacity: press, transform: `scale(${1.6 - press * 0.6})`}} />}
    <svg width="64" height="64" viewBox="0 0 24 24" style={{filter: 'drop-shadow(0 4px 6px rgba(0,0,0,.45))'}}>
      <path d="M3 2l7.5 19 2.6-7.6L21 11 3 2z" fill="#111" stroke="#fff" strokeWidth="1.4" strokeLinejoin="round" />
    </svg>
  </div>
);

const ElView: React.FC<{e: El; r: {y: number; h: number}; hot: number; typed: number; appear: number}> = ({e, r, hot, typed, appear}) => {
  const ring = hot > 0 ? `0 0 0 ${4 + hot * 4}px ${C.accent}` : 'none';
  const base: React.CSSProperties = {position: 'absolute', left: BX + PADX, top: r.y, width: BW - 2 * PADX, opacity: appear, transform: `translateY(${(1 - appear) * 20}px)`, fontFamily: SANS};
  const show = (v: string) => (e.k === 'field' && e.target ? v.slice(0, Math.round(v.length * typed)) : v);
  switch (e.k) {
    case 'h': return <div style={{...base, fontSize: 46, fontWeight: 800, color: C.ink, lineHeight: `${r.h}px`}}>{e.text}</div>;
    case 'text': return <div style={{...base, fontSize: 34, fontWeight: 500, color: C.sub, lineHeight: `${r.h}px`}}>{e.text}</div>;
    case 'btn': return (
      <div style={{...base, width: btnW(e.text), height: r.h, borderRadius: 14, background: e.primary ? C.blue : '#fff', color: e.primary ? '#fff' : C.blue, border: e.primary ? 'none' : `3px solid ${C.line}`,
        fontSize: 36, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: ring}}>{e.text}</div>);
    case 'field': return (
      <div style={base}>
        <div style={{fontSize: 30, fontWeight: 700, color: C.sub, height: 50}}>{e.label}</div>
        <div style={{minHeight: r.h - 60, border: `3px solid ${hot > 0 ? C.blue : C.line}`, borderRadius: 12, padding: '14px 22px', fontSize: e.value.length > 34 ? 27 : 36,
          fontFamily: e.value.includes('/') || e.value.includes('=') ? MONO : SANS, fontWeight: 700, color: C.ink, whiteSpace: 'pre-wrap', wordBreak: 'break-all', boxShadow: ring, lineHeight: '56px', display: 'flex', alignItems: 'center'}}>
          {show(e.value)}{e.target && typed > 0 && typed < 1 ? '|' : ''}
        </div>
      </div>);
    case 'radio': return (
      <div style={{...base, display: 'flex', gap: 60, alignItems: 'center', height: r.h}}>
        {e.opts.map((o, i) => {
          const on = i === e.sel && (!e.target || hot > 0 || typed >= 1);
          return <div key={o} style={{display: 'flex', alignItems: 'center', gap: 18, fontSize: 40, fontWeight: 700, color: C.ink}}>
            <div style={{width: 48, height: 48, borderRadius: 24, border: `5px solid ${on ? C.blue : C.sub}`, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: i === e.sel ? ring : 'none'}}>
              {on && <div style={{width: 24, height: 24, borderRadius: 12, background: C.blue}} />}</div>{o}</div>;
        })}
      </div>);
    case 'check': {
      const on = hot > 0 || typed >= 1;
      return <div style={{...base, display: 'flex', alignItems: 'center', gap: 22, height: r.h, fontSize: 38, fontWeight: 700, color: C.ink}}>
        <div style={{width: 52, height: 52, borderRadius: 8, border: `5px solid ${on ? C.blue : C.sub}`, background: on ? C.blue : '#fff', color: '#fff', fontSize: 40, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: ring}}>{on ? '✓' : ''}</div>{e.text}</div>;
    }
    case 'warn': return <div style={{...base, height: r.h, borderRadius: 14, background: e.red ? '#fce8e6' : '#fef7e0', color: e.red ? C.red : '#8a5a00', fontSize: 31, fontWeight: 800, display: 'flex', alignItems: 'center', padding: '0 26px', boxSizing: 'border-box'}}>⚠️  {e.text}</div>;
    case 'copy': return (
      <div style={base}>
        <div style={{fontSize: 30, fontWeight: 700, color: C.sub, height: 50}}>{e.label}</div>
        <div style={{height: r.h - 60, background: '#f1f3f4', borderRadius: 12, padding: '0 22px', display: 'flex', alignItems: 'center', justifyContent: 'space-between', fontFamily: MONO, fontSize: 28, color: C.ink, boxShadow: ring}}>
          <span>{e.value}</span>
          <span style={{fontFamily: SANS, fontSize: 28, fontWeight: 800, color: typed >= 1 ? C.green : C.blue, background: '#fff', borderRadius: 10, padding: '10px 18px', border: `2px solid ${C.line}`}}>{typed >= 1 ? '✓ Copied' : '⧉ Copy'}</span>
        </div>
      </div>);
  }
};

const Header: React.FC<{s: Scene; f: number}> = ({s, f}) => {
  const steps = [1, 2, 3, 4, 5, 6];
  const pop = spring({frame: f, fps: FPS, config: {damping: 14}});
  return (
    <>
      <div style={{position: 'absolute', top: 70, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 18}}>
        {steps.map((n) => <div key={n} style={{width: n === s.step ? 90 : 26, height: 26, borderRadius: 13, background: n < s.step ? '#4a5a80' : n === s.step ? C.accent : '#2a3550'}} />)}
      </div>
      <div style={{position: 'absolute', top: 130, left: 0, right: 0, textAlign: 'center', fontFamily: SANS, color: '#fff', transform: `scale(${0.85 + 0.15 * pop})`, opacity: pop}}>
        <div style={{fontSize: 40, fontWeight: 800, color: C.accent, letterSpacing: 3}}>{s.step === 6 ? 'LAST STEP' : `STEP ${s.step} OF 5`}</div>
        <div style={{fontSize: 76, fontWeight: 800, lineHeight: 1.1}}>{s.title}</div>
      </div>
    </>
  );
};

const SceneView: React.FC<{s: Scene; dur: number; vo: number}> = ({s, dur, vo}) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const L = layout(s.els);
  const targets = s.els.map((e, i) => ('target' in e && e.target ? i : -1)).filter((i) => i >= 0);
  // targets spread across the narration window
  const t0 = PAD_IN + 0.5, t1 = PAD_IN + vo + 0.1;
  const tt = targets.map((_, k) => t0 + ((t1 - t0) * (k + 1)) / (targets.length + 0.4));
  const gearPt: [number, number] = [BX + BW - 70, BY + 60];
  const pts = targets.map((i) => targetPoint(s.els[i], L[i]));
  if (s.gear) { pts.unshift(gearPt); tt.unshift(t0 - 0.1); targets.unshift(-2); }
  // cursor position: glide to each point over the 0.55 s before its click
  let cx = BX + BW - 120, cy = BY + 260, press = 0;
  for (let k = 0; k < pts.length; k++) {
    const a = tt[k] - 0.6, b = tt[k] - 0.05;
    const p = interpolate(t, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
    if (t >= a) { cx = cx + (pts[k][0] - cx) * p; cy = cy + (pts[k][1] - cy) * p; }
    const d = t - tt[k];
    if (d >= 0 && d < 0.35) press = 1 - d / 0.35;
  }
  const hotOf = (i: number) => { const k = targets.indexOf(i); if (k < 0) return 0; const d = t - tt[k]; return d >= 0 && d < 0.8 ? 1 - d / 0.8 : 0; };
  const typedOf = (i: number) => { const k = targets.indexOf(i); if (k < 0) return 1; return interpolate(t, [tt[k], tt[k] + 0.7], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}); };
  const bodyBottom = L.length ? L[L.length - 1].y + L[L.length - 1].h + 50 : BODY_Y + 200;
  const fadeIn = interpolate(f, [0, 8], [0, 1], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{opacity: fadeIn}}>
      <Header s={s} f={f} />
      {/* browser */}
      <div style={{position: 'absolute', left: BX, top: BY, width: BW, height: bodyBottom - BY, background: C.card, borderRadius: 26, boxShadow: '0 30px 80px rgba(0,0,0,.45)', overflow: 'hidden'}}>
        <div style={{height: 120, background: '#eef1f6', display: 'flex', alignItems: 'center', padding: '0 30px', gap: 14}}>
          {['#ff5f57', '#febc2e', '#28c840'].map((c) => <div key={c} style={{width: 22, height: 22, borderRadius: 11, background: c}} />)}
          <div style={{marginLeft: 20, flex: 1, height: 66, borderRadius: 33, background: '#fff', display: 'flex', alignItems: 'center', padding: '0 28px', fontFamily: SANS, fontWeight: 500, fontSize: 30, color: C.sub, overflow: 'hidden', whiteSpace: 'nowrap'}}>🔒 {s.url}</div>
          {s.gear && <div style={{fontSize: 52, marginLeft: 10, borderRadius: 30, boxShadow: t > tt[0] && t < tt[0] + 0.8 ? `0 0 0 6px ${C.accent}` : 'none'}}>⚙️</div>}
        </div>
      </div>
      {s.els.map((e, i) => <ElView key={i} e={e} r={L[i]} hot={hotOf(i)} typed={typedOf(i)} appear={interpolate(f, [4 + i * 3, 14 + i * 3], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />)}
      {/* bottom instruction card */}
      {(s.type || s.tip) && (
        <div style={{position: 'absolute', left: 50, right: 50, top: bodyBottom + 70, fontFamily: SANS, color: '#fff'}}>
          {s.type && <>
            <div style={{fontSize: 34, fontWeight: 800, color: C.yellow, letterSpacing: 2, marginBottom: 14}}>TYPE / PASTE THIS</div>
            <div style={{background: '#1c2540', border: '3px solid #3a4a75', borderRadius: 18, padding: '24px 28px', fontFamily: MONO, fontSize: s.type.length > 40 ? 29 : s.type.length > 32 ? 33 : 44, wordBreak: 'break-all', lineHeight: 1.35}}>{s.type}</div>
          </>}
          {s.tip && <div style={{marginTop: s.type ? 24 : 0, fontSize: 38, fontWeight: 700, color: '#c9d3ee', lineHeight: 1.3}}>💡 {s.tip}</div>}
        </div>
      )}
      <Cursor x={cx} y={cy} press={press} />
      <Sequence from={Math.round(PAD_IN * FPS)}><Audio src={staticFile(`ytsetup/vo${SCENES.indexOf(s)}.wav`)} /></Sequence>
      {tt.map((x, k) => <Sequence key={k} from={Math.round(x * FPS)} durationInFrames={15}><Audio src={staticFile('sfx/mg-click.mp3')} volume={0.5} /></Sequence>)}
      {dur > 0 && null}
    </AbsoluteFill>
  );
};

const Intro: React.FC = () => {
  const f = useCurrentFrame();
  const items = ['Create a Google Cloud project', 'Turn on the YouTube API', 'Set up the consent screen', 'Create the client + copy 2 keys', 'Get the Refresh token', 'Save the 3 keys in Claude'];
  return (
    <AbsoluteFill style={{fontFamily: SANS, color: '#fff', padding: '0 70px', justifyContent: 'center'}}>
      <div style={{fontSize: 44, fontWeight: 800, color: C.accent, letterSpacing: 3, opacity: interpolate(f, [0, 8], [0, 1])}}>~10 MINUTES · PAUSE ANY TIME</div>
      <div style={{fontSize: 108, fontWeight: 800, lineHeight: 1.02, margin: '20px 0 60px', transform: `scale(${0.9 + 0.1 * spring({frame: f, fps: FPS})})`, transformOrigin: 'left'}}>Connect your<br /><span style={{color: '#ff4e45'}}>YouTube</span> channel</div>
      {items.map((x, i) => {
        const a = interpolate(f, [8 + i * 5, 16 + i * 5], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        return <div key={x} style={{display: 'flex', alignItems: 'center', gap: 28, fontSize: 46, fontWeight: 700, marginBottom: 30, opacity: a, transform: `translateX(${(1 - a) * 40}px)`}}>
          <div style={{width: 72, height: 72, borderRadius: 36, background: i === 5 ? C.accent : '#2a3550', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 38, flexShrink: 0}}>{i === 5 ? '★' : i + 1}</div>{x}</div>;
      })}
      <Sequence from={Math.round(PAD_IN * FPS)}><Audio src={staticFile('ytsetup/vo0.wav')} /></Sequence>
    </AbsoluteFill>
  );
};

const Outro: React.FC<{from: number}> = ({from}) => {
  const f = useCurrentFrame() - from;
  if (f < 0) return null;
  const a = spring({frame: f, fps: FPS, config: {damping: 12}});
  return (
    <div style={{position: 'absolute', left: 50, right: 50, top: 1600, background: C.green, borderRadius: 24, padding: '34px 40px', fontFamily: SANS, color: '#fff', transform: `scale(${a})`, boxShadow: '0 20px 60px rgba(0,0,0,.4)'}}>
      <div style={{fontSize: 36, fontWeight: 700, opacity: 0.85}}>Then tell Claude:</div>
      <div style={{fontSize: 74, fontWeight: 800}}>“keys are in” ✅</div>
    </div>
  );
};

export const SetupGuide: React.FC = () => {
  const {fps} = useVideoConfig();
  let at = 0;
  const last = SCENES.length - 1;
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 20%, #1b2540, ${C.bg} 70%)`}}>
      {SCENES.map((s, i) => {
        const d = sceneDur(i);
        const from = Math.round(at * fps);
        at += d;
        return (
          <Sequence key={i} from={from} durationInFrames={Math.round(d * fps)}>
            {i === 0 ? <Intro /> : <SceneView s={s} dur={d} vo={(VO as number[])[i]} />}
            {i === last && <Outro from={Math.round((PAD_IN + (VO as number[])[i] * 0.85) * fps)} />}
            <Audio src={staticFile('sfx/mg-swoosh.mp3')} volume={0.25} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
