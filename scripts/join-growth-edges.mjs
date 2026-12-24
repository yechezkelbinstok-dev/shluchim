// Makes the line two areas have in common one line in the growth map's shape files (web/growth.html), so that the
// page's borders, drawn where two areas meet, are whole.
//
// Owner, Dec 24: "why are borders coming out as not lines but rather broken". A border two areas share was often in the
// files twice: once as each area's own edge, the same line after rounding, or the same line with a point on one side
// the other lacks. The page draws a border only where a line is the edge of two areas, so it left those pieces out.
// Here each point that lies on another edge's line (within half a step of the file's grid) is put on that line too, and
// the lines are found again from the points; the light files are then made again from the full ones, in the same way
// build-growth-geo.mjs makes them, so that a shared line is thinned once for both sides.
//
// Run from the repository root:  node scripts/join-growth-edges.mjs   (build-growth-geo.mjs runs it after it writes)
import fs from 'node:fs';
import mapshaper from 'mapshaper';
import * as topojson from 'topojson-client';

const LIGHT = 'interval=6000'; // (as in build-growth-geo.mjs)
const FILES = [
  ['web/data/growth-world-geo-hi.json', 'web/data/growth-world-geo.json', 'regions'],
  ['web/data/growth-world-past-hi.json', 'web/data/growth-world-past.json', 'past'],
];

// each point of the file that lies on another line's straight piece (not at its ends) is put into that piece
function addPoints(t) {
  const abs = t.arcs.map((a) => { let x = 0, y = 0; return a.map(([dx, dy]) => [(x += dx), (y += dy)]); });
  const C = 64, cell = new Map(), at = (x, y) => `${Math.floor(x / C)},${Math.floor(y / C)}`;
  abs.forEach((ps, k) => {
    for (let i = 1; i < ps.length; i++) {
      const [ax, ay] = ps[i - 1], [bx, by] = ps[i], n = Math.max(1, Math.ceil(Math.hypot(bx - ax, by - ay) / C)), seen = new Set();
      for (let s = 0; s <= n; s++) { const key = at(ax + ((bx - ax) * s) / n, ay + ((by - ay) * s) / n); if (!seen.has(key)) { seen.add(key); (cell.get(key) || cell.set(key, []).get(key)).push(k, i); } }
    }
  });
  const points = new Map(); for (const ps of abs) for (const p of ps) points.set(`${p[0]},${p[1]}`, p);
  const add = new Map(); // "arc,piece" -> [[u, x, y]]
  for (const [x, y] of points.values()) {
    const cx = Math.floor(x / C), cy = Math.floor(y / C);
    for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) {
      const list = cell.get(`${cx + dx},${cy + dy}`); if (!list) continue;
      for (let j = 0; j < list.length; j += 2) {
        const k = list[j], i = list[j + 1], [ax, ay] = abs[k][i - 1], [bx, by] = abs[k][i];
        if ((x === ax && y === ay) || (x === bx && y === by)) continue;
        const vx = bx - ax, vy = by - ay, L = vx * vx + vy * vy; if (!L) continue;
        const u = ((x - ax) * vx + (y - ay) * vy) / L; if (u <= 0 || u >= 1) continue;
        if (Math.abs((x - ax) * vy - (y - ay) * vx) / Math.sqrt(L) > 0.5) continue;
        const key = `${k},${i}`, e = add.get(key) || add.set(key, []).get(key); if (!e.some((q) => q[1] === x && q[2] === y)) e.push([u, x, y]);
      }
    }
  }
  let n = 0;
  t.arcs = abs.map((ps, k) => {
    const out = [ps[0]];
    for (let i = 1; i < ps.length; i++) { const e = add.get(`${k},${i}`); if (e) { e.sort((a, b) => a[0] - b[0]); for (const [, x, y] of e) out.push([x, y]); n += e.length; } out.push(ps[i]); }
    let px = 0, py = 0; return out.map(([x, y]) => { const d = [x - px, y - py]; px = x; py = y; return d; });
  });
  return n;
}

const asGeoJSON = (t, layer) => JSON.stringify({ type: 'FeatureCollection', features: t.objects[layer].geometries.map((g) => topojson.feature(t, g)) });
async function topo(geojson, layer, simplify, q) {
  const out = await mapshaper.applyCommands(`-i in.json ${simplify ? `-simplify ${simplify} keep-shapes` : ''} -rename-layers ${layer} -o out.json format=topojson quantization=${q}`, { 'in.json': geojson });
  return JSON.parse(out['out.json']);
}
const same = (a, b, layer) => { const ga = a.objects[layer].geometries, gb = b.objects[layer].geometries;
  if (ga.length !== gb.length || ga.some((g, i) => JSON.stringify(g.properties) !== JSON.stringify(gb[i].properties))) throw new Error(`${layer}: the areas or their order changed`); };
// (the page's borders where two areas meet, and the length of those lines in the file's grid steps)
const meshLength = (t, layer) => { const m = topojson.mesh(t, t.objects[layer], (a, b) => a !== b); let s = 0; for (const l of m.coordinates) for (let i = 1; i < l.length; i++) s += Math.hypot(l[i][0] - l[i - 1][0], l[i][1] - l[i - 1][1]); return s; };
// (the properties as build-growth-geo.mjs writes them)
const tidy = (t, layer) => { for (const g of t.objects[layer].geometries) { const p = g.properties; for (const k of Object.keys(p)) if (p[k] === undefined || p[k] === null || p[k] === '') delete p[k]; } return t; };

// one pair of files: the full one's lines joined, the light one made again from it (`fresh`: the light one is new,
// made here for the first time, as scripts/build-growth-shetach-geo.py has it)
export async function joinFile(hiFile, loFile, layer, fresh = false) {
  const hi = JSON.parse(fs.readFileSync(hiFile, 'utf8')), lo = fresh ? null : JSON.parse(fs.readFileSync(loFile, 'utf8'));
  const before = [meshLength(hi, layer), lo ? meshLength(lo, layer) : 0];
  const added = addPoints(hi);
  const hi2 = tidy(await topo(asGeoJSON(hi, layer), layer, '', 1000000), layer); same(hi, hi2, layer);
  const lo2 = tidy(await topo(asGeoJSON(hi2, layer), layer, LIGHT, 100000), layer); if (lo) same(lo, lo2, layer);
  fs.writeFileSync(hiFile, JSON.stringify(hi2)); fs.writeFileSync(loFile, JSON.stringify(lo2));
  console.log(`${layer}: ${added} points put on lines; borders ${before.map((x) => x.toFixed(0)).join(' / ')} -> ${[meshLength(hi2, layer), meshLength(lo2, layer)].map((x) => x.toFixed(0)).join(' / ')} degrees (full / light)`);
}
export async function joinEdges() {
  for (const [hiFile, loFile, layer] of FILES) await joinFile(hiFile, loFile, layer);
}
if (import.meta.url === `file://${process.argv[1]}`) await joinEdges();
