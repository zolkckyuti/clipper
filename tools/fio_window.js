// Download a time window of the Aspire Frame.io share (f.io/0wk6hURW) the way the web player streams it: open the share
// page, take the HLS master the player requests, then fetch the variant's init + segments with the page's own session.
// Usage: node tools/fio_window.js <share url> <t0> <t1> <out_dir> [variant substring, default 2160]
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [share, t0s, t1s, out, want = '2160'] = process.argv.slice(2); const t0 = +t0s, t1 = +t1s;
  const b = await chromium.launch(); const ctx = await b.newContext(); const p = await ctx.newPage();
  let master = null; p.on('request', (r) => { if (!master && /main\.m3u8/.test(r.url())) master = r.url(); });
  await p.goto(share, {waitUntil: 'networkidle', timeout: 90000}); await p.waitForTimeout(4000);
  if (!master) { try { await p.click('video', {timeout: 5000}); } catch (e) {} await p.waitForTimeout(6000); }
  if (!master) { console.log('NO MASTER'); await b.close(); process.exit(1); }
  const get = async (u) => { const r = await ctx.request.get(u); if (!r.ok()) throw new Error(r.status() + ' ' + u.slice(0, 90)); return r.body(); };
  const M = (await get(master)).toString(); const base = master.replace(/[^/]+$/, '');
  const uris = [...M.matchAll(/^(?!#)(\S+\.m3u8)/gm)].map((m) => m[1]).concat([...M.matchAll(/URI="([^"]+\.m3u8)"/g)].map((m) => m[1]));
  const pick = {v: uris.find((u) => u.includes(want)), a: uris.find((u) => /aud|aac/.test(u))};
  fs.mkdirSync(out, {recursive: true});
  for (const [tag, rel] of Object.entries(pick)) {
    const pu = new URL(rel, base).href; const pl = (await get(pu)).toString(); const pb = pu.replace(/[^/]+$/, '');
    const init = pl.match(/#EXT-X-MAP:URI="([^"]+)"/)[1]; let t = 0, start = null; const segs = [];
    for (const m of pl.matchAll(/#EXTINF:([\d.]+),\s*\n(\S+)/g)) { const d = +m[1]; if (t + d > t0 && t < t1) { segs.push(m[2]); if (start === null) start = t; } t += d; }
    const fd = fs.openSync(path.join(out, tag + '.mp4'), 'w'); fs.writeSync(fd, await get(new URL(init, pb).href));
    for (const s of segs) fs.writeSync(fd, await get(new URL(s, pb).href)); fs.closeSync(fd);
    console.log(tag, segs.length, 'segments from', start);
  }
  await b.close();
})().catch((e) => { console.log('ERR', e.message); process.exit(1); });
