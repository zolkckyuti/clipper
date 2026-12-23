// Paper cut-outs in a 3D set: an SVG drawing is rasterised each pose, gets a white cut edge and paper grain, and is put on a bendable sheet
// with real thickness (stacked layers behind it), so it takes light and throws shadows like card.
import * as THREE from 'three';
import {renderToStaticMarkup} from 'react-dom/server';
import type {ReactElement} from 'react';
export type Box = [number, number, number, number]; // svg viewBox; svg (0,0) is the foot point
export type PaperP = {key: string; el: ReactElement; box: Box; px?: number; p: [number, number, number]; s?: number; ry?: number; rx?: number; rz?: number; bend?: number; curl?: number; edge?: number};
const FILTER = (r: number) => `<filter id="cut" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="${r}"/><feGaussianBlur stdDeviation="${r * 0.45}"/><feComponentTransfer><feFuncA type="linear" slope="9" intercept="-3.6"/></feComponentTransfer><feComposite in2="SourceAlpha" operator="over" result="m"/><feFlood flood-color="#fffaf0"/><feComposite in2="m" operator="in" result="w"/><feMerge><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`;
let grain: HTMLCanvasElement | null = null;
export const noise = (size: number, lo: number, hi: number, seed = 7) => { const c = document.createElement('canvas'); c.width = c.height = size; const g = c.getContext('2d')!, d = g.createImageData(size, size); let r = seed;
  for (let i = 0; i < d.data.length; i += 4) { r = (r * 16807) % 2147483647; const v = lo + (hi - lo) * (r / 2147483647); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0);
  const o = document.createElement('canvas'); o.width = o.height = size; const h = o.getContext('2d')!; h.filter = 'blur(0.7px)'; h.drawImage(c, 0, 0); h.globalAlpha = 0.5; h.filter = 'blur(2px)'; h.drawImage(c, 0, 0, size * 3, size * 3); return o; };
const LAYERS = 5;
export class Paper {
  g = new THREE.Group(); c = document.createElement('canvas'); sil = document.createElement('canvas'); tex: THREE.CanvasTexture; stex: THREE.CanvasTexture; geo: THREE.PlaneGeometry; base: Float32Array; last = '';
  constructor(public box: Box, px: number) {
    const [, , w, h] = box; this.c.width = this.sil.width = Math.round(w * px); this.c.height = this.sil.height = Math.round(h * px);
    this.tex = new THREE.CanvasTexture(this.c); this.stex = new THREE.CanvasTexture(this.sil);
    for (const t of [this.tex, this.stex]) { t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4; }
    this.geo = new THREE.PlaneGeometry(w / 100, h / 100, 6, 16); this.geo.translate((box[0] + w / 2) / 100, -(box[1] + h / 2) / 100, 0); this.base = Float32Array.from(this.geo.attributes.position.array);
    const o = {alphaTest: 0.5, alphaToCoverage: true, side: THREE.DoubleSide, roughness: 0.92, metalness: 0};
    const front = new THREE.MeshStandardMaterial({...o, map: this.tex, emissiveMap: this.tex, emissive: '#ffffff', emissiveIntensity: 0.3}), card = new THREE.MeshStandardMaterial({...o, map: this.stex, color: '#e2d2bb'});
    for (let i = 0; i < LAYERS; i++) { const m = new THREE.Mesh(this.geo, i === 0 || i === LAYERS - 1 ? front : card); m.position.z = -i * 0.011; m.castShadow = i === 0; m.receiveShadow = true; this.g.add(m); }
  }
  async draw(p: PaperP) {
    const [x, y, w, h] = this.box, mk = renderToStaticMarkup(p.el); if (mk === this.last) return; this.last = mk;
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${x} ${y} ${w} ${h}" width="${this.c.width}" height="${this.c.height}">${FILTER(p.edge ?? 9)}<g filter="url(#cut)">${mk}</g></svg>`;
    const im = new Image(); im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); await im.decode();
    const g = this.c.getContext('2d')!, s = this.sil.getContext('2d')!; grain ??= noise(256, 90, 255);
    g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, this.c.width, this.c.height); g.drawImage(im, 0, 0, this.c.width, this.c.height);
    s.globalCompositeOperation = 'source-over'; s.clearRect(0, 0, this.sil.width, this.sil.height); s.drawImage(this.c, 0, 0); s.globalCompositeOperation = 'source-in'; s.fillStyle = '#fff'; s.fillRect(0, 0, this.sil.width, this.sil.height);
    g.globalCompositeOperation = 'source-atop'; g.globalAlpha = 0.1; g.fillStyle = g.createPattern(grain, 'repeat')!; g.fillRect(0, 0, this.c.width, this.c.height); g.globalAlpha = 1;
    this.tex.needsUpdate = this.stex.needsUpdate = true;
  }
  place(p: PaperP) {
    this.g.position.set(...p.p); this.g.scale.setScalar(p.s ?? 1); this.g.rotation.set(p.rx ?? 0, p.ry ?? 0, p.rz ?? 0);
    const a = this.geo.attributes.position, b = this.base, H = -this.box[1] / 100, W = this.box[2] / 200, bend = p.bend ?? 0, curl = p.curl ?? 0.08;
    for (let i = 0; i < a.count; i++) { const X = b[i * 3], Y = b[i * 3 + 1], k = Math.max(0, Y) / H; a.setXYZ(i, X + bend * k * k, Y - Math.abs(bend) * 0.18 * k * k, curl * (1 - (X / W) ** 2) * k); }
    a.needsUpdate = true; this.geo.computeVertexNormals();
  }
}
