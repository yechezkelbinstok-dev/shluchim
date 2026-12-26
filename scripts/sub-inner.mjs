// The sub-shetachim's lines as the map draws them (owner, Dec 20: the sub-shetachim "look unnecessarily ... messy";
// dotted outlines ran round every coast and along every border the map already draws). Each region's outline
// (web/data/sub.json, from scripts/build-sub.mjs) less the stretches on its head shliach's own outer edge (a coast, a
// border with the next shetach or the next country): what's left is only where the region divides its shetach's land,
// from the head shliach's own or from another region. Written into sub.json beside the outlines, as features with
// `inner` (the whole outlines stay, for a region's outline when it's picked and for placing its name). Run after
// scripts/build-sub.mjs (npm run build runs it); run again, it replaces its own lines.
import fs from 'node:fs';
import path from 'node:path';
import * as topojson from 'topojson-client';

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const subFile = path.join(ROOT, 'web', 'data', 'sub.json');
const sub = JSON.parse(fs.readFileSync(subFile, 'utf8'));
const topo = JSON.parse(fs.readFileSync(path.join(ROOT, 'web', 'data', 'geo.json'), 'utf8'));
const areas = topo.objects.areas;
const shetachOf = (g) => (g.properties || {}).shetach || '';

// (a stretch is on the edge when it's within TOL km of it all along: the regions are cut to the map's own land, so on
// its edge they run on its very points, rounded to a metre)
const TOL = 0.05, CELL = 0.1;
const kx = (lat) => 111.32 * Math.cos((lat * Math.PI) / 180), KY = 110.57;

// a shetach's outer edge (its coasts and the borders where the land beside it isn't its), as segments in a grid
const edges = new Map();
function edgeOf(shetach) {
  if (edges.has(shetach)) return edges.get(shetach);
  const mine = (g) => shetachOf(g) === shetach;
  const mesh = topojson.mesh(topo, areas, (a, b) => (a === b ? mine(a) : mine(a) !== mine(b)));
  const grid = gridOf(mesh.coordinates);
  edges.set(shetach, grid);
  return grid;
}
// lines as segments in a grid
function gridOf(lines) {
  const grid = new Map();
  for (const line of lines) for (let i = 0; i < line.length - 1; i++) {
    const [a, b] = [line[i], line[i + 1]];
    const [x0, x1] = [Math.min(a[0], b[0]), Math.max(a[0], b[0])], [y0, y1] = [Math.min(a[1], b[1]), Math.max(a[1], b[1])];
    for (let gx = Math.floor(x0 / CELL); gx <= Math.floor(x1 / CELL); gx++) for (let gy = Math.floor(y0 / CELL); gy <= Math.floor(y1 / CELL); gy++) {
      const k = `${gx},${gy}`;
      if (!grid.has(k)) grid.set(k, []);
      grid.get(k).push([a, b]);
    }
  }
  return grid;
}
// a region's own outline (as one shape: not the state lines between its parts; with the borders a neighbour draws), for a
// region inside it: the line it shares with that region is that region's
const regionEdges = new Map();
function regionEdgeOf(id) {
  if (!regionEdges.has(id)) regionEdges.set(id, gridOf(sub.features.filter((f) => f.properties.id === id && f.geometry.type === 'MultiLineString' && !f.properties.inner).flatMap((f) => f.geometry.coordinates)));
  return regionEdges.get(id);
}
// how far (km) a point is from a shetach's outer edge (Infinity if not near it)
function apart(grid, [x, y]) {
  let best = Infinity;
  const sx = kx(y);
  for (let gx = Math.floor(x / CELL) - 1; gx <= Math.floor(x / CELL) + 1; gx++) for (let gy = Math.floor(y / CELL) - 1; gy <= Math.floor(y / CELL) + 1; gy++) {
    for (const [a, b] of grid.get(`${gx},${gy}`) || []) {
      const ax = (a[0] - x) * sx, ay = (a[1] - y) * KY, bx = (b[0] - x) * sx, by = (b[1] - y) * KY;
      const dx = bx - ax, dy = by - ay, l2 = dx * dx + dy * dy;
      const t = l2 ? Math.max(0, Math.min(1, -(ax * dx + ay * dy) / l2)) : 0;
      best = Math.min(best, Math.hypot(ax + t * dx, ay + t * dy));
    }
  }
  return best;
}

const parentOf = new Map(sub.features.filter((f) => f.properties.parent).map((f) => [f.properties.id, f.properties.parent]));
const withinOf = new Map(sub.features.filter((f) => f.properties.within).map((f) => [f.properties.id, f.properties.within]));
const outlines = sub.features.filter((f) => f.geometry.type === 'MultiLineString' && !f.properties.inner);
const out = [];
let kept = 0, dropped = 0;
for (const f of outlines) {
  if (f.properties.dup) continue; // (a border two regions share: drawn once, with the first)
  const grid = edgeOf(parentOf.get(f.properties.id)), up = withinOf.get(f.properties.id), upGrid = up && regionEdgeOf(up);
  const onEdge = (a, b) => [a, b, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]].every((p) => apart(grid, p) <= TOL)
    || (!!upGrid && [a, b, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]].every((p) => apart(upGrid, p) <= TOL));
  const lines = [];
  for (const l of f.geometry.coordinates) {
    let run = null;
    for (let i = 0; i < l.length - 1; i++) {
      if (onEdge(l[i], l[i + 1])) { dropped++; if (run && run.length > 1) lines.push(run); run = null; continue; }
      kept++;
      if (!run) run = [l[i]];
      run.push(l[i + 1]);
    }
    if (run && run.length > 1) lines.push(run);
  }
  // (a closed outline that's all inland starts and ends on one point: joined, its corner there is rounded like the rest)
  if (lines.length) out.push({ type: 'Feature', geometry: { type: 'MultiLineString', coordinates: lines }, properties: { id: f.properties.id, state: f.properties.state, inner: true } });
}
sub.features = [...sub.features.filter((f) => !f.properties.inner), ...out];
fs.writeFileSync(subFile, JSON.stringify(sub));
console.log(`web/data/sub.json: ${out.length} inner lines; ${kept} stretches kept, ${dropped} on a shetach's own edge left out`);
