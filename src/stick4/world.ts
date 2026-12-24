// Realistic world, fast: each background is one path-traced Blender picture (tools/bl, --plate) with its depth. Here the picture is laid back over
// that depth as a mesh, so the camera can move through it, and the drawn characters stand inside it as cards (hidden by things in front, with a
// soft shadow on the surface behind them). Units are metres, z is up, exactly as in Blender.
import * as THREE from 'three';
import {renderToStaticMarkup} from 'react-dom/server';
import type {ReactElement} from 'react';
import {staticFile} from 'remotion';
export type V = [number, number, number];
export type Plate = {mesh: THREE.Mesh; m: THREE.Matrix4; ty: number; spare: number};
type Meta = {spare?: number; m: number[][]; tx: number; ty: number; w: number; h: number};
const FAR = 900;
/** views that also have a <view>_b plate: the same picture without our building */
const BEHIND = ['far', 'down', 'cling'];
export const loadPlate = async (n: string): Promise<Plate> => {
  const hid = BEHIND.includes(n) ? await loadPlate(n + '_b') : null;
  const u = (e: string) => staticFile(`stick/plates/${n}.${e}`), [j, b, tex] = await Promise.all([fetch(u('json')).then((r) => r.json()) as Promise<Meta>, fetch(u('bin')).then((r) => r.arrayBuffer()), new THREE.TextureLoader().loadAsync(u('jpg'))]);
  const d = new Float32Array(b), {w, h, tx, ty} = j, N = w * h, JUMP = 1.12;
  // back layer: what is behind an edge, grown a little way under the thing in front, so a moving camera sees no hole
  let src = new Int32Array(N); for (let k = 0; k < N; k++) src[k] = k;
  for (let it = 0; it < 36; it++) { const nx = src.slice(); for (let y = 0, k = 0; y < h; y++) for (let x = 0; x < w; x++, k++) { let q = src[k]; const z = d[q] * JUMP; let best = z;
    if (x && d[src[k - 1]] > best) { q = src[k - 1]; best = d[q]; } if (x < w - 1 && d[src[k + 1]] > best) { q = src[k + 1]; best = d[q]; } if (y && d[src[k - w]] > best) { q = src[k - w]; best = d[q]; } if (y < h - 1 && d[src[k + w]] > best) q = src[k + w]; nx[k] = q; } src = nx; }
  tex.colorSpace = THREE.NoColorSpace; tex.generateMipmaps = false; tex.minFilter = THREE.LinearFilter;
  const mat = new THREE.ShaderMaterial({uniforms: {map: {value: tex}, haze: {value: 0}, sat: {value: 1}, gam: {value: 1}}, side: THREE.DoubleSide,
    vertexShader: 'attribute float dep; varying vec2 u; varying float d; void main(){ u = uv; d = dep; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform sampler2D map; uniform float haze; uniform float sat; uniform float gam; varying vec2 u; varying float d; void main(){ vec3 c = pow(texture2D(map, u).rgb, vec3(gam)); c = mix(vec3(dot(c, vec3(0.3, 0.59, 0.11))) * vec3(0.94, 0.99, 1.08), c, sat); bool sky = d > ${FAR - 6}.0; float k = 1.0 - exp(-d * haze); gl_FragColor = vec4(sky && haze > 0.0 ? min(c * vec3(1.12, 1.2, 1.3), 1.0) : mix(c, vec3(0.70, 0.80, 0.92), k), 1.0); }`});
  const layer = (back: boolean) => { const pos = new Float32Array(N * 3), uv = new Float32Array(N * 2), dep = new Float32Array(N), ix = new Uint32Array(N * 6); let n = 0;
    for (let y = 0, k = 0; y < h; y++) for (let x = 0; x < w; x++, k++) { const q = back ? src[k] : k, z = d[q], qx = q % w, qy = (q - qx) / w; pos[k * 3] = ((2 * x) / (w - 1) - 1) * tx * z; pos[k * 3 + 1] = (1 - (2 * y) / (h - 1)) * ty * z; pos[k * 3 + 2] = -z; uv[k * 2] = qx / (w - 1); uv[k * 2 + 1] = 1 - qy / (h - 1); dep[k] = z; }
    for (let y = 1; y < h; y++) for (let x = 1; x < w; x++) { const e = y * w + x, a = e - w - 1, b2 = e - w, c = e - 1; if (back && src[a] === a && src[b2] === b2 && src[c] === c && src[e] === e) continue; const lo = Math.min(dep[a], dep[b2], dep[c], dep[e]), hi = Math.max(dep[a], dep[b2], dep[c], dep[e]); if (hi > lo * JUMP) continue; ix[n++] = a; ix[n++] = c; ix[n++] = b2; ix[n++] = b2; ix[n++] = c; ix[n++] = e; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setAttribute('dep', new THREE.BufferAttribute(dep, 1)); g.setIndex(new THREE.BufferAttribute(ix.slice(0, n), 1)); return g; };
  const m = new THREE.Matrix4().set(...(j.m.flat() as Parameters<THREE.Matrix4['set']>)), mesh = new THREE.Mesh(layer(false), mat), back = hid ? hid.mesh : new THREE.Mesh(layer(true), mat); mesh.add(back); // last safety: the plain picture far behind everything, so a gap is never black
  const G = 890, pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-tx * G, ty * G, -G, tx * G, ty * G, -G, -tx * G, -ty * G, -G, tx * G, -ty * G, -G]), 3)); pg.setAttribute('uv', new THREE.BufferAttribute(new Float32Array([0, 1, 1, 1, 0, 0, 1, 0]), 2)); pg.setAttribute('dep', new THREE.BufferAttribute(new Float32Array([150, 150, 150, 150]), 1)); pg.setIndex([0, 2, 1, 1, 2, 3]);
  const safe = new THREE.Mesh(pg, mat.clone()); (safe.material as THREE.ShaderMaterial).uniforms = mat.uniforms; (safe.material as THREE.ShaderMaterial).depthWrite = false; safe.renderOrder = -1; safe.frustumCulled = false; mesh.add(safe); back.frustumCulled = false; mesh.matrixAutoUpdate = false; mesh.matrix.copy(m); mesh.frustumCulled = false;
  if (hid) { mesh.remove(safe); hid.mesh.matrix.identity(); mat.uniforms.haze = (hid.mesh.material as THREE.ShaderMaterial).uniforms.haze; const hm = hid.mesh.material as THREE.ShaderMaterial; hm.polygonOffset = true; hm.polygonOffsetFactor = 2; hm.polygonOffsetUnits = 8; }
  return {mesh, m, ty, spare: j.spare ?? 0.84};
};
/** one drawn character on a flat card. p = the point where its feet are; n = way the card faces ('cam' or a fixed direction); wall: shadow offset */
export type CardP = {key: string; el: ReactElement; box: [number, number, number, number]; px?: number; p: V; h: number; roll?: number; n?: V; sh?: {o: V; a: number; b: number; flat?: boolean}; tint?: V; blur?: number; toLens?: number; /** a picture from public/ in place of a drawing (tools/bl/prop.py) */ pic?: string; /** part of the picture shown: x0, y0, x1, y1 (0..1) */ clip?: [number, number, number, number]; /** see-through */ op?: number; /** colour left in it, 0..1 (the frozen world of script 003) */ sat?: number};
export class Card {
  c = document.createElement('canvas'); s = document.createElement('canvas'); t = new THREE.CanvasTexture(this.c); st = new THREE.CanvasTexture(this.s); g = new THREE.Group(); a: THREE.Mesh; b: THREE.Mesh; last = '';
  constructor(public box: CardP['box'], px: number) {
    const [x, y, w, h] = box; this.c.width = Math.round(w * px); this.c.height = Math.round(h * px); this.s.width = this.c.width >> 1; this.s.height = this.c.height >> 1;
    for (const q of [this.t, this.st]) { q.colorSpace = THREE.NoColorSpace; q.premultiplyAlpha = true; q.anisotropy = 4; }
    const geo = new THREE.PlaneGeometry(w / 410, h / 410); geo.translate((x + w / 2) / 410, -(y + h / 2) / 410, 0);
    const mk = (map: THREE.Texture) => new THREE.MeshBasicMaterial({map, transparent: true, premultipliedAlpha: true, side: THREE.DoubleSide, depthWrite: false, toneMapped: false});
    this.a = new THREE.Mesh(geo, mk(this.t)); this.b = new THREE.Mesh(geo, mk(this.st)); this.b.renderOrder = 1; this.a.renderOrder = 2; this.g.add(this.a, this.b);
  }
  async draw(p: CardP) {
    const mk = p.pic ? p.pic + (p.clip ?? '') : renderToStaticMarkup(p.el), sat = Math.round((p.sat ?? 1) * 20) / 20, id = mk + sat; if (id === this.last) return; this.last = id; const [x, y, w, h] = this.box, im = new Image();
    im.src = p.pic ? staticFile(p.pic) : 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${x} ${y} ${w} ${h}" width="${this.c.width}" height="${this.c.height}">${mk}</svg>`); await im.decode();
    const g = this.c.getContext('2d')!, s = this.s.getContext('2d')!; g.clearRect(0, 0, this.c.width, this.c.height); g.filter = p.blur || sat < 1 ? `${p.blur ? `blur(${p.blur}px) ` : ''}saturate(${sat})` : 'none'; const [ca, cb, cc, cd] = p.clip ?? [0, 0, 1, 1]; g.drawImage(im, ca * im.width, cb * im.height, (cc - ca) * im.width, (cd - cb) * im.height, ca * this.c.width, cb * this.c.height, (cc - ca) * this.c.width, (cd - cb) * this.c.height); this.t.needsUpdate = true;
    if (p.sh) { s.globalCompositeOperation = 'source-over'; s.clearRect(0, 0, this.s.width, this.s.height); s.filter = `blur(${p.sh.b}px)`; s.drawImage(this.c, 0, 0, this.s.width, this.s.height); s.filter = 'none'; s.globalCompositeOperation = 'source-in'; s.fillStyle = '#0a0814'; s.fillRect(0, 0, this.s.width, this.s.height); this.st.needsUpdate = true; }
  }
  place(p: CardP, cam: THREE.Camera) {
    const at = new THREE.Vector3(...p.p); if (p.toLens) { const f = new THREE.Vector3(0, 0, -1).applyQuaternion(cam.quaternion); at.lerp(cam.position.clone().addScaledVector(f, 0.075).add(new THREE.Vector3(0, 0, -p.h * 0.25)), p.toLens); }
    const n = p.n ? new THREE.Vector3(...p.n) : new THREE.Vector3(cam.position.x - at.x, cam.position.y - at.y, 0); n.normalize();
    const up = new THREE.Vector3(0, 0, 1), r = new THREE.Vector3().crossVectors(up, n).normalize(), u = new THREE.Vector3().crossVectors(n, r), M = new THREE.Matrix4().makeBasis(r, u, n), roll = new THREE.Matrix4().makeRotationZ(p.roll ?? 0);
    for (const [m, o] of [[this.a, [0, 0, 0]], [this.b, p.sh?.o ?? [0, 0, 0]]] as [THREE.Mesh, V][]) { m.matrixAutoUpdate = false; m.matrix.makeTranslation(at.x + o[0], at.y + o[1], at.z + o[2]);
      if (m === this.b && p.sh?.flat) m.matrix.multiply(new THREE.Matrix4().makeBasis(r, new THREE.Vector3(0.35, 0.75, 0), new THREE.Vector3(0, 0, 1))); else m.matrix.multiply(M);
      m.matrix.multiply(roll).scale(new THREE.Vector3(p.h, p.h, p.h)); }
    (this.a.material as THREE.MeshBasicMaterial).opacity = p.op ?? 1; this.b.visible = !!p.sh; (this.b.material as THREE.MeshBasicMaterial).opacity = p.sh?.a ?? 0; (this.a.material as THREE.MeshBasicMaterial).color.setRGB(...(p.tint ?? [1, 1, 1]), THREE.LinearSRGBColorSpace);
  }
}
/** a silk thread through the points (metres), always facing the camera; w = width in thousandths of the distance, glint = where the light runs, 0..1 */
export type ThreadP = {pts: V[]; w?: number; glint?: number; a?: number; /** colour, 0..1 (default silk) */ col?: V; /** hair: thick at the start, thin at the end */ taper?: boolean};
export class Threads {
  g = new THREE.Group(); mat = new THREE.ShaderMaterial({transparent: true, depthWrite: false, side: THREE.DoubleSide, vertexShader: 'attribute vec2 q; varying vec2 v; void main(){ v = q; gl_Position = projectionMatrix * viewMatrix * vec4(position, 1.0); }', uniforms: {glint: {value: -1}, a: {value: 1}, col: {value: new THREE.Vector3(0.78, 0.86, 0.96)}}, fragmentShader: 'uniform float glint; uniform float a; uniform vec3 col; varying vec2 v; void main(){ float e = 1.0 - abs(v.y); float g = exp(-pow((v.x - glint) * 14.0, 2.0)); float core = smoothstep(0.0, 0.5, e); gl_FragColor = vec4(mix(col, vec3(1.0), g), core * a * (0.62 + 0.38 * max(g, step(col.r, 0.4)))); }'});
  set(ts: ThreadP[], cam: THREE.Camera) {
    for (const c of [...this.g.children]) { this.g.remove(c); (c as THREE.Mesh).geometry.dispose(); ((c as THREE.Mesh).material as THREE.Material).dispose(); }
    for (const t of ts) { const cv = new THREE.CatmullRomCurve3(t.pts.map((p) => new THREE.Vector3(...p))), N = t.taper ? 14 : 60, pos: number[] = [], q: number[] = [], ix: number[] = [];
      for (let i = 0; i <= N; i++) { const k = i / N, p = cv.getPoint(k), d = cv.getTangent(k), e = p.clone().sub(cam.position), L = e.length(), s = d.cross(e).normalize().multiplyScalar(((t.w ?? 1.6) / 1000) * L * (t.taper ? 1.05 - k : 1 + 1.1 * Math.exp(-Math.pow((k - (t.glint ?? -1)) * 14, 2)))); pos.push(p.x + s.x, p.y + s.y, p.z + s.z, p.x - s.x, p.y - s.y, p.z - s.z); q.push(k, 1, k, -1); if (i) { const b = i * 2; ix.push(b - 2, b - 1, b, b, b - 1, b + 1); } }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('q', new THREE.Float32BufferAttribute(q, 2)); g.setIndex(ix); const m = this.mat.clone(); m.uniforms.glint.value = t.glint ?? -1; m.uniforms.a.value = t.a ?? 1; if (t.col) m.uniforms.col.value = new THREE.Vector3(...t.col); const o = new THREE.Mesh(g, m); o.frustumCulled = false; o.renderOrder = 3; this.g.add(o); }
  }
}
