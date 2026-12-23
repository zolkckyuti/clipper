// Moving cars on the avenues, in the middle lanes that tools/bl/street.py leaves empty for the plates (same coordinates and car sizes).
import * as THREE from 'three';
const COLORS = ['#f0b21c', '#f0b21c', '#f0b21c', '#b9babd', '#2a2a30', '#a8232a', '#2c4f8f', '#dcdcd8'], AV = [-93, 7, 107], Y0 = -230, Y1 = 700, SPAN = Y1 - Y0;
/** [x0, x1, y0, y1, z0, z1, colour: null = paint] */
const PARTS: [number, number, number, number, number, number, string | null][] = [[-0.92, 0.92, -2.3, 2.3, 0.35, 0.95, null], [-0.8, 0.8, -1.25, 1, 0.95, 1.4, '#1c2a38'], [-0.7, 0.7, -0.9, 0.7, 1.38, 1.48, null], [-0.8, 0.8, -2.36, -2.28, 0.58, 0.8, '#ff3a26'], [-0.8, 0.8, 2.28, 2.36, 0.58, 0.8, '#fff0cc']];
export class Traffic {
  g = new THREE.Group(); cars: {x: number; y: number; v: number; d: number}[] = []; parts: THREE.InstancedMesh[] = []; mat: THREE.ShaderMaterial;
  constructor() {
    const rnd = (n: number) => { const q = Math.sin(n * 127.1 + 3.7) * 43758.5453; return q - Math.floor(q); }; let n = 0; const col: string[] = [];
    AV.forEach((ax, i) => [6.7, 11.3].forEach((k, l) => { const d = l ? 1 : -1; for (let y = Y0; y < Y1 - 6; y += 6.6 + 9 * rnd(n + 500)) { this.cars.push({x: ax + k, y, v: 10.5 + i, d}); col.push(COLORS[Math.floor(rnd(n) * COLORS.length)]); n++; } }));
    this.mat = new THREE.ShaderMaterial({uniforms: {haze: {value: 0}}, vertexShader: 'varying vec3 c; varying float d; void main(){ vec4 p = modelViewMatrix * instanceMatrix * vec4(position, 1.0); float up = normal.z > 0.5 ? 0.92 : (abs(normal.x) > 0.5 ? 0.55 : 0.68); c = instanceColor * up; d = -p.z; gl_Position = projectionMatrix * p; }', fragmentShader: 'uniform float haze; varying vec3 c; varying float d; void main(){ gl_FragColor = vec4(mix(c, vec3(0.70, 0.80, 0.92), 1.0 - exp(-d * haze)), 1.0); }'});
    for (const [x0, x1, y0, y1, z0, z1, c] of PARTS) { const b = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0); b.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); const m = new THREE.InstancedMesh(b, this.mat, n); m.frustumCulled = false; for (let i = 0; i < n; i++) { const q = new THREE.Color().setStyle(c ?? col[i], THREE.LinearSRGBColorSpace); m.setColorAt(i, q); } this.parts.push(m); this.g.add(m); }
  }
  at(t: number, haze: number) { this.mat.uniforms.haze.value = haze; const m = new THREE.Matrix4(), r = new THREE.Matrix4(); this.cars.forEach((c, i) => { const y = Y0 + ((((c.y - Y0 + c.d * c.v * t) % SPAN) + SPAN) % SPAN); m.makeTranslation(c.x, y, 0).multiply(r.makeRotationZ(c.d < 0 ? Math.PI : 0)); for (const p of this.parts) p.setMatrixAt(i, m); }); for (const p of this.parts) p.instanceMatrix.needsUpdate = true; }
}
