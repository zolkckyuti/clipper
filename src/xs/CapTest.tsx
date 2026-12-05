// Proof comp for the copied caption system (user 2026-12-05): mounts Captions exactly as XSF does (font gate, same data),
// on a plain dark backdrop. The same file is rendered from the reference repo to compare stills pixel for pixel.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Captions, useFonts} from './XSCaptions';
import type {FData} from './XSCaptions';
import captest from './captest.json';

export const CapTest: React.FC = () => {
  const ok = useFonts();
  if (!ok) return null;
  return (
    <AbsoluteFill style={{background: 'linear-gradient(180deg, #3a3a3a 0%, #1c1c1c 100%)'}}>
      <Captions d={captest as unknown as FData} />
    </AbsoluteFill>
  );
};
