// Overlay / CC layers copied VERBATIM from revwhoprick1-ship-it/me-editing @ claude/charming-gates-tzhexl (853e836), src/xs/XSF.tsx:
// Overlay (snow / meme video overlays, lines 944-955), PooriCC (1247-1315), VipfxCC (1401-1450), SeCC (1487-1547) and
// BlackFlash (1549-1560). Code unchanged; imports re-pointed at the copied modules and an export line added. Do not re-tune.
import React from 'react';
import {AbsoluteFill, interpolate, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
import {W, H, clamp} from './XSCaptions';
import type {Ev, FData} from './XSCaptions';
import {
  clamp01,
  cyclicEase,
  EASE_DISPLACE,
  EASE_SNAP_OUT,
  EASE_TEXT_ZOOM_16,
  EASE_TEXT_ZOOM_51,
  EASE_TEXT_ZOOM_74,
  EASE_VIPFX_CIRCLE,
  EASE_VIPFX_COLOR_SCALE,
  EASE_VIPFX_FADE_TT,
  EASE_VIPFX_SCALE_DOWN,
  EASE_VIPFX_SCALE_UP,
  elasticEase,
  evalPooriShake,
  evalPooriSlideBlur,
  evalSeFlicker,
  evalSeShake1,
  evalSeShake2,
  evalSeShake3,
  evalVipfxShake1,
  evalVipfxShake2,
  lerp,
} from './pooriMath';

// Meme / snow / optical video overlay (keyed .webm or black-bg screen-blended; supports e.opacity)
const Overlay: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame(); const n = e.f1 - e.f0;
  const o = interpolate(f, [0, 3, Math.max(4, n - 4), Math.max(5, n)], [0, 1, 1, 0], clamp) * (e.opacity ?? 1.0);
  const alpha = e.src!.endsWith('.webm');
  return (
    <AbsoluteFill style={{mixBlendMode: alpha ? 'normal' : 'screen', opacity: o, pointerEvents: 'none'}}>
      <OffthreadVideo src={staticFile(e.src!)} transparent={alpha} startFrom={Math.round((e.from_ ?? 0) * d.fps)} muted style={{width: W, height: H, objectFit: 'cover'}} />
    </AbsoluteFill>
  );
};


//   gold: Group 2 L1-L8 (warm color-dodge #ffa900 @ 0.496 + screen golden halation bloom #884f00 @ 0.498)
const PooriCC: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const mode = (e.mode ?? 'cc1').toLowerCase();
  const strength = e.intensity ?? 1.0;
  // Smooth fade-in/out for short CC bursts (red/gold aura shots), full hold for continuous cc1/cc2
  const isBurst = mode === 'red' || mode === 'gold';
  const fadeF = isBurst ? Math.min(4, Math.floor(n / 4)) : 0;
  const env = fadeF > 0 ? interpolate(f, [0, fadeF, n - fadeF, n], [0, 1, 1, 0], clamp) * strength : strength;

  if (mode === 'red') {
    // Group 1 L5 channelmap(red=0, green=4, blue=4, alpha=3) + L3 center exposure(+0.17, gamma=0.81)
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{backdropFilter: 'contrast(1.16) brightness(1.06)', background: 'rgba(255,0,0,0.92)', mixBlendMode: 'multiply'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 68% 58% at 50% 48%, rgba(255,65,45,0.28) 0%, transparent 72%)', mixBlendMode: 'screen'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,255,255,0.12) 0%, rgba(0,0,0,0.34) 100%)', mixBlendMode: 'overlay'}} />
      </AbsoluteFill>
    );
  }

  if (mode === 'gold') {
    // Group 2 L7 warm amber glaze (#ffa900) + L8 screen golden threshold halation (#884f00) + soft-light warm olive tint
    // Uses smooth soft-light + screen (avoids CSS 8-bit color-dodge banding on dark studio hair/shadows)
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,198,64,0.42) 0%, rgba(255,148,18,0.28) 100%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill
          style={{
            background: 'radial-gradient(ellipse 78% 68% at 50% 44%, rgba(255,232,140,0.42) 0%, rgba(230,145,24,0.26) 48%, rgba(136,79,0,0.16) 78%, transparent 100%)',
            mixBlendMode: 'screen',
          }}
        />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,245,200,0.14) 0%, rgba(40,20,0,0.24) 100%)', mixBlendMode: 'overlay'}} />
      </AbsoluteFill>
    );
  }

  const isCC2 = mode === 'cc2';
  return (
    <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
      {/* L3/L37 gradientoverlay2 (#fff -> #000, alpha=0.25, blendMode=1) */}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,255,255,0.14) 0%, rgba(0,0,0,0.22) 100%)', mixBlendMode: 'overlay'}} />
      {/* L4/L35 center .circle gaussianblur(2.0) + exposure(+0.50 EV) luminous subject spotlight */}
      <AbsoluteFill
        style={{
          background: 'radial-gradient(ellipse 56% 48% at 50% 47%, rgba(255,255,255,0.20) 0%, rgba(255,255,255,0.06) 56%, transparent 100%)',
          mixBlendMode: 'soft-light',
        }}
      />
      {/* L5-L7 / L31-L34 dual linear-dodge feathered edge bloom (stretchsegment 900 + wipe2 feather 100) */}
      <AbsoluteFill
        style={{
          background: 'linear-gradient(90deg, rgba(58,248,252,0.08) 0%, transparent 24%, transparent 74%, rgba(120,143,228,0.11) 100%)',
          mixBlendMode: 'screen',
        }}
      />
      {/* L33 multiply cyan-teal (-177.5°, sat=0.70, op=0.35) + L36 soft-light cool teal (-123.2°) */}
      {isCC2 && (
        <>
          <AbsoluteFill style={{background: 'rgba(18,168,185,0.16)', mixBlendMode: 'multiply'}} />
          <AbsoluteFill style={{background: 'rgba(65,155,215,0.18)', mixBlendMode: 'soft-light'}} />
        </>
      )}
    </AbsoluteFill>
  );
};


// vipfx Color Correction Real-Time Lift Stack (`kind='vipfx_cc'`, mode='cc1'|'cc1_aura'|'cc2'|'cc2_dark')
const VipfxCC: React.FC<{e: Ev; d: FData}> = ({e}) => {
  const f = useCurrentFrame();
  const n = Math.max(1, e.f1 - e.f0);
  const mode = (e.mode ?? 'cc1').toLowerCase();
  const strength = e.intensity ?? 1.0;
  const isBurst = mode === 'cc1_aura' || mode === 'cc2_dark';
  const fadeF = isBurst ? Math.min(4, Math.floor(n / 4)) : 0;
  const env = fadeF > 0 ? interpolate(f, [0, fadeF, n - fadeF, n], [0, 1, 1, 0], clamp) * strength : strength;

  if (mode === 'cc1_aura') {
    // CC+SHAKE #1 L20-L25: warm screen colorhot + Orton soft-light contrast + overlay top-down lighting + subtle 10Hz flicker
    const fl = 0.5 + 0.5 * Math.sin(f * 2.1);
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 72% 62% at 50% 44%, rgba(255,215,170,0.22) 0%, rgba(255,95,45,0.14) 55%, transparent 100%)', mixBlendMode: 'screen'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,255,255,0.18) 0%, rgba(136,136,136,0.24) 100%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill style={{background: '#ffffff', mixBlendMode: 'screen', opacity: 0.04 * fl}} />
      </AbsoluteFill>
    );
  }
  if (mode === 'cc2') {
    // CC+SHAKE #2 L3-L9: warm colortemperature(6.30) + soft lighten halation + radial soft-light + violet-purple rays(#8c1ef6)
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(255,232,196,0.12) 0%, rgba(25,35,68,0.16) 100%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 64% 56% at 50% 44%, rgba(255,255,255,0.18) 0%, transparent 72%)', mixBlendMode: 'soft-light'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 75% 50% at 15% 22%, rgba(140,30,246,0.14) 0%, transparent 68%)', mixBlendMode: 'screen'}} />
      </AbsoluteFill>
    );
  }
  if (mode === 'cc2_dark') {
    // CC+SHAKE #2 L11-L25: moody desaturated vignette + bottom-dark multiply gradient + subtle #ff5566 lightglow
    return (
      <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
        <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,0.48) 0%, transparent 55%)', mixBlendMode: 'multiply'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse 68% 60% at 50% 46%, rgba(255,140,150,0.12) 0%, rgba(0,0,0,0.34) 100%)', mixBlendMode: 'overlay'}} />
      </AbsoluteFill>
    );
  }
  // Default cc1 (CC+SHAKE #1 L3-L13): moody bottom-dark multiply vignette + soft-light vibrance + cool cyan-blue overlay glaze (-118.8°)
  return (
    <AbsoluteFill style={{opacity: env, pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,0.46) 0%, rgba(0,0,0,0.10) 42%, transparent 72%)', mixBlendMode: 'multiply'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse 76% 64% at 50% 44%, rgba(255,255,255,0.12) 0%, rgba(0,0,0,0.28) 100%)', mixBlendMode: 'multiply'}} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(110,195,245,0.12) 0%, rgba(45,105,180,0.08) 100%)', mixBlendMode: 'overlay'}} />
    </AbsoluteFill>
  );
};



// Speed Edits CC Real-Time Overlay Stack (`kind='se_cc'`, mode='cc1'|'cc2'|'cc3', decoded from footage/packs/speededits/cc.xml):
//   L1 gradientoverlay2(#fff/#00b9ff -> #000, a=0.25)
//   L3 Circle 1 radial center +0.50 EV spotlight + natural vignette
//   L4-L5 dual linear-dodge feathered edge bloom
//   L6 CC1 ONLY: Rectangle 5 pure black #000000 with flicker2(freq=4.37 Hz, mag=0.75) -> exact Limes black flashing!
const SeCC: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const absT = (e.f0 + f) / d.fps;
  const mode = (e.mode ?? 'cc1').toLowerCase();
  const strength = e.intensity ?? 1.0;
  const isCC1 = mode === 'cc1';
  const isCC2 = mode === 'cc2';
  const isCC3 = mode === 'cc3';
  const flickerScale = e.flicker ?? (isCC1 ? 1.0 : 0.0);
  const blackPeak = (e.opacity ?? 0.28) * flickerScale;
  const blackAlpha = blackPeak > 0.005
    ? evalSeFlicker(absT, e.freq ?? 4.37, e.mag ?? 0.75, 0) * (blackPeak / 0.75)
    : 0;

  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {/* L1 gradientoverlay2 (#fff or #00b9ff -> #000, alpha=0.25) */}
      <AbsoluteFill
        style={{
          opacity: strength,
          background: isCC2
            ? 'linear-gradient(180deg, rgba(0,185,255,0.16) 0%, rgba(0,185,255,0.04) 48%, rgba(0,0,0,0.24) 100%)'
            : 'linear-gradient(180deg, rgba(255,255,255,0.12) 0%, transparent 45%, rgba(0,0,0,0.22) 100%)',
          mixBlendMode: 'overlay',
        }}
      />
      {/* L3 Circle 1 center .circle (+0.50 EV radial spotlight + subtle edge vignette) */}
      <AbsoluteFill
        style={{
          opacity: strength,
          background: 'radial-gradient(ellipse 54% 46% at 50% 46%, rgba(255,255,255,0.20) 0%, rgba(255,255,255,0.05) 55%, rgba(0,0,0,0.14) 100%)',
          mixBlendMode: 'soft-light',
        }}
      />
      {/* L4-L5 Rectangle 3 & 4 linear-dodge feathered edge highlight bloom */}
      <AbsoluteFill
        style={{
          opacity: strength * (isCC1 ? 0.72 : 1.0),
          background: isCC2
            ? 'linear-gradient(90deg, rgba(58,248,252,0.10) 0%, transparent 26%, transparent 72%, rgba(120,143,228,0.13) 100%)'
            : 'linear-gradient(90deg, rgba(215,248,255,0.07) 0%, transparent 26%, transparent 74%, rgba(185,205,255,0.09) 100%)',
          mixBlendMode: 'screen',
        }}
      />
      {/* L6 CC3 moody desaturated glaze */}
      {isCC3 && (
        <AbsoluteFill style={{opacity: strength, backdropFilter: 'saturate(0.72) contrast(1.04)'}} />
      )}
      {/* L6 CC1 Black Flashing (Rectangle 5 #000000 + flicker2 freq=4.37 Hz, mag=0.75) */}
      {blackAlpha > 0.005 && (
        <AbsoluteFill style={{background: '#000000', opacity: Math.min(0.62, blackAlpha)}} />
      )}
    </AbsoluteFill>
  );
};

// Standalone Speed Edits Black Flashing effect (`kind='blackflash'`, cc.xml CC1 Rectangle 5 flicker2)
const BlackFlash: React.FC<{e: Ev; d: FData}> = ({e, d}) => {
  const f = useCurrentFrame();
  const absT = (e.f0 + f) / d.fps;
  const freq = e.freq ?? 4.37;
  const mag = e.mag ?? 0.75;
  const peak = e.opacity ?? 0.28;
  const a = evalSeFlicker(absT, freq, mag, e.f0 * 0.01) * (peak / Math.max(0.1, mag)) * (e.intensity ?? 1.0);
  if (a < 0.005) return null;
  return <AbsoluteFill style={{background: '#000000', opacity: Math.min(0.65, a), pointerEvents: 'none'}} />;
};


export {Overlay, PooriCC, VipfxCC, SeCC, BlackFlash};
