// The shluchim's own areas in and round Cincinnati, without the official lines' steps (owner, Dec 28: "All of it should
// not be these horrendous straight line. It's not about straight lines are fine, so I'm not telling you to round it
// everywhere. I'm just saying I don't like the weird steps"). Four areas, worked out together so they meet with no gap:
//   cincinnati        Levik Gourarie: the City of Cincinnati with the towns inside its line (Norwood, St. Bernard,
//                     Elmwood Place), less Creeger's
//   cincinnati-uc     Yitzchak Creeger: Clifton, Northside, CUF and Corryville (the city's 2020 neighbourhoods)
//   cincinnati-mangel Yisroel Mangel: the suburbs with Jews (below)
//   cincinnati-north  Yosef Kalmanson: the Northern Suburbs with Jews (below)
// Each is smoothed on a 30 m grid: its notches closed and its spikes cut (a closing, then an opening: a straight line
// stays straight, a step goes), with its neighbours' land beside it counted as its own while that's done, so a border
// two areas share isn't an edge of either; then where both claim a cell it goes to the one with more of its own land
// round it (a blur of each area's own cells), which takes the steps out of the borders between them too. Kentucky
// counts as the city's while it's worked out, so its edge along the river stays the river (scripts/build-sub.mjs cuts
// it to the shetach's land). Written to data/shapes/<id>.geojson (the city's to cincinnati-city.geojson).
// Run: node scripts/cincinnati-areas.cjs <folder> — the folder with CAGIS's GeoJSON: city.geojson (CINC_PLANNING/
// Cincinnati_Neighborhoods/MapServer/1), sna.geojson (the 2020 SNA, layer 0 of the same) and towns.geojson
// (Countywide_Layers/IdentifyLayers/MapServer/12, Regional Cities And Townships).
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), R = path.join(ROOT, 'node_modules') + '/';
const pc = require(R + 'polygon-clipping'), simplify = require(R + 'simplify-js'), { contours } = require(R + 'd3-contour');
const dir = process.argv[2];
const read = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const polys = (g) => (g.type === 'Polygon' ? [g.coordinates] : g.coordinates);
const outer = (ps) => pc.union(...ps.map((p) => [[p[0]]])); // (holes filled)
const lat0 = 39.2, lon0 = -84.45, kx = 111.32 * Math.cos((lat0 * Math.PI) / 180), ky = 110.57;
const area = (ps) => ps.reduce((a, p) => a + p.reduce((b, r, i) => { let s = 0; for (let j = 0; j < r.length - 1; j++) s += r[j][0] * r[j + 1][1] - r[j + 1][0] * r[j][1]; return b + (i ? -1 : 1) * Math.abs(s / 2); }, 0), 0) * kx * ky;

// ---- the areas as they are
const towns = read(path.join(dir, 'towns.geojson')).features.filter((f) => f.geometry);
const town = (county, names) => { const fs_ = towns.filter((f) => f.properties.COUNTYNAME === county && names.includes(f.properties.BND_NAME));
  const missing = names.filter((n) => !fs_.some((f) => f.properties.BND_NAME === n)); if (missing.length) throw new Error(`no town ${missing} in ${county}`);
  return fs_.flatMap((f) => polys(f.geometry)); };
const CITY = outer(read(path.join(dir, 'city.geojson')).features.flatMap((f) => polys(f.geometry)));
const HOODS = ['Clifton', 'CUF', 'Corryville', 'Northside'];
const sna = read(path.join(dir, 'sna.geojson')).features.filter((f) => HOODS.includes(f.properties.SNA_NAME));
if (sna.length !== HOODS.length) throw new Error('missing a neighbourhood');
const UC = pc.intersection(pc.union(...sna.flatMap((f) => polys(f.geometry)).map((p) => [p])), CITY);
// (the city's odd ends left out of Gourarie's area: the strip along the river to the west, Riverside and Sayler Park, and
// Mt. Washington with California, a loop to the east that hangs on by the river; owner, Dec 29: "take out these weird
// shmekels")
const TRIM_HOODS = ['Sayler Park', 'Riverside', 'Mt. Washington', 'California'];
const trimF = read(path.join(dir, 'sna.geojson')).features.filter((f) => TRIM_HOODS.includes(f.properties.SNA_NAME));
if (trimF.length !== TRIM_HOODS.length) throw new Error('missing a neighbourhood to leave out');
const TRIM = trimF.flatMap((f) => polys(f.geometry));
// (Roselawn, the city's neighbourhood by Golf Manor and Amberley, is Mangel's: owner, Dec 29, "add roselawn to mangel")
const roseF = read(path.join(dir, 'sna.geojson')).features.filter((f) => f.properties.SNA_NAME === 'Roselawn');
if (roseF.length !== 1) throw new Error('no Roselawn');
const ROSELAWN = roseF.flatMap((f) => polys(f.geometry));
// (the towns by where the Jews live: the 2019 Greater Cincinnati Jewish Community Study, Table 2.6 and its sub-regions,
// Table 2.7. Mangel's: the suburbs of its Central and East region, with Anderson, Milford and Loveland; Kalmanson's: Mason,
// Deerfield (Kings Mills), West Chester and Fairfield, the Outer Suburbs to the north, and Liberty Township
// between them, which it doesn't name (it's in its Outlying OH), not to leave a bite out of the middle. Its Westside's suburbs
// (Delhi, Cheviot) and the towns it doesn't name are left out.)
const SUB = [
  ...town('HAMILTON', ['AMBERLEY VILLAGE', 'GOLF MANOR', 'DEER PARK', 'SILVERTON', 'COLUMBIA TOWNSHIP', // Amberley/Pleasant Ridge (Ridgewood)
    'BLUE ASH', 'MONTGOMERY', 'SYMMES TOWNSHIP', // Blue Ash/Montgomery
    'EVENDALE', 'SHARONVILLE', 'SPRINGDALE', 'GLENDALE', 'FOREST PARK', // Evendale/North Central
    'SYCAMORE TOWNSHIP', 'INDIAN HILL', 'MADEIRA', // Kenwood/Indian Hill
    'MARIEMONT', 'TERRACE PARK', // Mariemont/Madisonville
    'WYOMING', 'SPRINGFIELD TOWNSHIP', 'READING', 'MOUNT HEALTHY', // Wyoming/Finneytown
    'ANDERSON TOWNSHIP', 'NEWTOWN', 'MILFORD', // Anderson, and Milford (Other Outer)
    'LOVELAND']), // (Loveland's Hamilton and Clermont County parts: its Warren County part is Kalmanson's)
  ...town('BUTLER', ['SHARONVILLE']), ...town('CLERMONT', ['MILFORD', 'LOVELAND']), ...ROSELAWN];
const NOR = [...town('WARREN', ['MASON', 'DEERFIELD TOWNSHIP', 'LOVELAND']), ...town('BUTLER', ['WEST CHESTER TOWNSHIP', 'FAIRFIELD', 'LIBERTY TOWNSHIP']),
  ...town('HAMILTON', ['FAIRFIELD'])];
// (the suburbs' towns are joined on the grid, not with polygon-clipping, which can't join so many: each town's own
// land, the holes between them filled, less the city's; Kalmanson's less Mangel's too)
const counties = read(path.join(ROOT, '.cache', fs.readdirSync(path.join(ROOT, '.cache')).filter((f) => /^us-counties-\w+\.geojson$/.test(f)).sort().pop())).features;
const KY = counties.filter((f) => ['21015', '21117', '21037'].includes(f.properties.GEOID)).flatMap((f) => polys(f.geometry));
const AREAS = [
  { id: 'cincinnati', file: 'cincinnati-city', land: pc.difference(CITY, UC, ...TRIM.map((p) => [p]), ...ROSELAWN.map((p) => [p])), extra: KY, trim: TRIM, rc: 0.6, ro: 0.5 },
  { id: 'cincinnati-uc', land: UC, rc: 0.3, ro: 0.25 },
  { id: 'cincinnati-mangel', towns: SUB, rc: 1.2, ro: 0.7 },
  { id: 'cincinnati-north', towns: NOR, rc: 1.2, ro: 0.7 },
];

// ---- the grid
const cell = 0.03, all = AREAS.flatMap((a) => a.land || a.towns);
const xs = all.flatMap((p) => p[0].map((q) => (q[0] - lon0) * kx)), ys = all.flatMap((p) => p[0].map((q) => (q[1] - lat0) * ky));
const X0 = Math.min(...xs) - 4, Y0 = Math.min(...ys) - 4, nx = Math.ceil((Math.max(...xs) + 4 - X0) / cell), ny = Math.ceil((Math.max(...ys) + 4 - Y0) / cell), n = nx * ny;
const toLL = ([x, y]) => [+(lon0 + (X0 + x * cell) / kx).toFixed(6), +(lat0 + (Y0 + y * cell) / ky).toFixed(6)];
const fill = (ps) => { const m = new Uint8Array(n), rows = Array.from({ length: ny }, () => []);
  for (const p of ps) for (const ring of p) { const pts = ring.map(([lon, lat]) => [((lon - lon0) * kx - X0) / cell, ((lat - lat0) * ky - Y0) / cell]);
    for (let a = 0, b = pts.length - 1; a < pts.length; b = a++) { const [xa, ya] = pts[a], [xb, yb] = pts[b]; if (ya === yb) continue;
      for (let j = Math.max(0, Math.ceil(Math.min(ya, yb))); j < Math.min(ny, Math.ceil(Math.max(ya, yb))); j++) rows[j].push(xa + ((j - ya) * (xb - xa)) / (yb - ya)); } }
  for (let j = 0; j < ny; j++) { const xr = rows[j].sort((p, q) => p - q); for (let t = 0; t + 1 < xr.length; t += 2) for (let i = Math.max(0, Math.ceil(xr[t])); i <= Math.min(nx - 1, Math.floor(xr[t + 1])); i++) m[j * nx + i] = 1; }
  return m; };
// distance (km) to the nearest cell that's on (chamfer)
const dist = (on) => { const d = new Float32Array(n); for (let k = 0; k < n; k++) d[k] = on[k] ? 0 : 1e9; const b = Math.SQRT2;
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const k = j * nx + i; let v = d[k];
    if (i > 0) v = Math.min(v, d[k - 1] + 1); if (j > 0) { v = Math.min(v, d[k - nx] + 1); if (i > 0) v = Math.min(v, d[k - nx - 1] + b); if (i < nx - 1) v = Math.min(v, d[k - nx + 1] + b); } d[k] = v; }
  for (let j = ny - 1; j >= 0; j--) for (let i = nx - 1; i >= 0; i--) { const k = j * nx + i; let v = d[k];
    if (i < nx - 1) v = Math.min(v, d[k + 1] + 1); if (j < ny - 1) { v = Math.min(v, d[k + nx] + 1); if (i < nx - 1) v = Math.min(v, d[k + nx + 1] + b); if (i > 0) v = Math.min(v, d[k + nx - 1] + b); } d[k] = v; }
  for (let k = 0; k < n; k++) d[k] *= cell; return d; };
const not = (m) => { const o = new Uint8Array(n); for (let k = 0; k < n; k++) o[k] = m[k] ? 0 : 1; return o; };
const grow = (m, r) => { const d = dist(m), o = new Uint8Array(n); for (let k = 0; k < n; k++) o[k] = d[k] <= r ? 1 : 0; return o; };
const shrink = (m, r) => { const d = dist(not(m)), o = new Uint8Array(n); for (let k = 0; k < n; k++) o[k] = d[k] > r ? 1 : 0; return o; };
const blur = (m, k, passes) => { let f = Float32Array.from(m);
  for (let p = 0; p < passes; p++) {
    const a = new Float32Array(n), b = new Float32Array(n), w = 2 * k + 1;
    for (let j = 0; j < ny; j++) { let s = 0; const row = j * nx; for (let i = -k; i <= k; i++) s += f[row + Math.min(nx - 1, Math.max(0, i))];
      for (let i = 0; i < nx; i++) { a[row + i] = s / w; s += f[row + Math.min(nx - 1, i + k + 1)] - f[row + Math.max(0, i - k)]; } }
    for (let i = 0; i < nx; i++) { let s = 0; for (let j = -k; j <= k; j++) s += a[Math.min(ny - 1, Math.max(0, j)) * nx + i];
      for (let j = 0; j < ny; j++) { b[j * nx + i] = s / w; s += a[Math.min(ny - 1, j + k + 1) * nx + i] - a[Math.max(0, j - k) * nx + i]; } }
    f = b; }
  return f; };

// ---- each area's own cells (one area a cell, in the list's order), its smoothed shape, its weight round each cell
// (the towns, each with its holes filled, joined; then the holes between them)
const fillTowns = (ps) => { const m = new Uint8Array(n); for (const p of ps) { const t = fill([[p[0]]]); for (let k = 0; k < n; k++) if (t[k]) m[k] = 1; }
  const out = new Uint8Array(n), stack = []; // (what's outside, reached from the grid's edge)
  for (let i = 0; i < nx; i++) stack.push(i, (ny - 1) * nx + i); for (let j = 0; j < ny; j++) stack.push(j * nx, j * nx + nx - 1);
  while (stack.length) { const k = stack.pop(); if (out[k] || m[k]) continue; out[k] = 1; const i = k % nx, j = (k - i) / nx;
    if (i > 0) stack.push(k - 1); if (i < nx - 1) stack.push(k + 1); if (j > 0) stack.push(k - nx); if (j < ny - 1) stack.push(k + nx); }
  for (let k = 0; k < n; k++) m[k] = out[k] ? 0 : 1; return m; };
const own = new Uint8Array(n);
for (const [i, a] of AREAS.entries()) { const m = a.land ? fill(a.land) : fillTowns(a.towns); for (let k = 0; k < n; k++) if (m[k] && !own[k]) own[k] = i + 1; } // (the first in the list has it)
const ky_ = fill(KY);
// (little bits of a suburb's land, or no one's, that the city all but closes round, a notch under about 1.6 km across,
// are the city's: owner, Dec 29, on the bite between Pleasant Ridge and Oakley: "use your seichel ... little areas like
// these should be obviously part of the city". Not the odd ends left out above, nor Kentucky.)
{
  const ci = AREAS.findIndex((a) => a.id === 'cincinnati') + 1, ui = AREAS.findIndex((a) => a.id === 'cincinnati-uc') + 1;
  const city = new Uint8Array(n); for (let k = 0; k < n; k++) city[k] = own[k] === ci || own[k] === ui ? 1 : 0;
  const closed = shrink(grow(city, 0.8), 0.8), trim = fill([...TRIM, ...ROSELAWN]);
  let moved = 0; for (let k = 0; k < n; k++) if (closed[k] && !city[k] && !trim[k] && !ky_[k]) { own[k] = ci; moved++; }
  console.log(`the city takes in ${(moved * cell * cell).toFixed(2)} km² of notches`);
}
// (no holes: land no one has that the areas and Kentucky close in goes to the area it borders most; the city's odd ends
// left out above go to a suburb beside them, never back to the city: Mt. Washington and California to Mangel's, by
// Anderson. Riverside and Sayler Park border Delhi, no one's, so they stay out.)
{
  const ci = AREAS.findIndex((a) => a.id === 'cincinnati') + 1, trim = fill(TRIM);
  const free = (k) => !own[k] && !ky_[k], out = new Uint8Array(n), stack = [];
  for (let i = 0; i < nx; i++) stack.push(i, (ny - 1) * nx + i); for (let j = 0; j < ny; j++) stack.push(j * nx, j * nx + nx - 1);
  while (stack.length) { const k = stack.pop(); if (out[k] || !free(k)) continue; out[k] = 1; const i = k % nx, j = (k - i) / nx;
    if (i > 0) stack.push(k - 1); if (i < nx - 1) stack.push(k + 1); if (j > 0) stack.push(k - nx); if (j < ny - 1) stack.push(k + nx); }
  const seen = new Uint8Array(n);
  for (let k0 = 0; k0 < n; k0++) {
    if (seen[k0] || out[k0] || !free(k0)) continue;
    const comp = [], border = new Map(), st = [k0]; let trimmed = 0; seen[k0] = 1;
    while (st.length) { const k = st.pop(); comp.push(k); if (trim[k]) trimmed++; const i = k % nx, j = (k - i) / nx;
      for (const q of [i > 0 ? k - 1 : -1, i < nx - 1 ? k + 1 : -1, j > 0 ? k - nx : -1, j < ny - 1 ? k + nx : -1]) {
        if (q < 0) continue; if (free(q)) { if (!seen[q]) { seen[q] = 1; st.push(q); } } else if (own[q]) border.set(own[q], (border.get(own[q]) || 0) + 1); } }
    const odd = trimmed * 2 > comp.length;
    const best = [...border].filter(([a]) => !(odd && a === ci)).sort((x, y) => y[1] - x[1])[0];
    if (!best) continue;
    for (const k of comp) own[k] = best[0];
    if (comp.length * cell * cell > 0.05) console.log(`a hole of ${(comp.length * cell * cell).toFixed(2)} km² to ${AREAS[best[0] - 1].id}`);
  }
}
for (const [i, a] of AREAS.entries()) {
  a.mine = new Uint8Array(n); for (let k = 0; k < n; k++) a.mine[k] = own[k] === i + 1 || (a.extra && ky_[k] && !own[k]) ? 1 : 0;
}
for (const [i, a] of AREAS.entries()) {
  // (its neighbours' land within 0.6 km of it, as its own while it's smoothed: a border it shares isn't an edge)
  const near = grow(a.mine, 0.6), base = new Uint8Array(n);
  for (let k = 0; k < n; k++) base[k] = a.mine[k] || (near[k] && AREAS.some((b, j) => j !== i && b.mine[k])) ? 1 : 0;
  a.shape = grow(shrink(shrink(grow(base, a.rc), a.rc), a.ro), a.ro);
  if (a.trim) { const t = fill(a.trim); for (let k = 0; k < n; k++) if (t[k]) a.shape[k] = 0; } // (the ends left out stay out)
  a.weight = blur(a.mine, 5, 3); // (about 150 m: a border between two areas loses its steps, not its line)
  a.dist = dist(a.mine);
}
const label = new Uint8Array(n);
for (let k = 0; k < n; k++) {
  let best = 0, score = -Infinity;
  for (const [i, a] of AREAS.entries()) if (a.shape[k]) { const s = a.weight[k] - 1e-3 * a.dist[k]; if (s > score) { score = s; best = i + 1; } }
  label[k] = best;
}

// ---- traced, area by area
const simp = (ps) => ps.map((p) => p.map((r) => { const s = simplify(r.map(([x, y]) => ({ x: x * kx, y: y * ky })), 0.012, true).map((q) => [+(q.x / kx).toFixed(5), +(q.y / ky).toFixed(5)]); if (s[0][0] !== s[s.length - 1][0] || s[0][1] !== s[s.length - 1][1]) s.push(s[0]); return s; }).filter((r) => r.length >= 4)).filter((p) => p.length && p[0].length >= 4);
const inRing = (p, r) => { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const [xi, yi] = r[i], [xj, yj] = r[j]; if ((yi > p[1]) !== (yj > p[1]) && p[0] < ((xj - xi) * (p[1] - yi)) / (yj - yi) + xi) c = !c; } return c; };
const ABOUT = {
  'cincinnati': 'Rabbi Levik Gourarie\'s area: the City of Cincinnati (CAGIS, Cincinnati City Boundary) with the towns inside its line filled in (Norwood, St. Bernard, Elmwood Place), less Rabbi Creeger\'s, Roselawn (Rabbi Mangel\'s) and the city\'s odd ends (Riverside and Sayler Park; Mt. Washington and California, which go to Rabbi Mangel\'s); the little notches it closes round are its own',
  'cincinnati-uc': 'Rabbi Yitzchak Creeger\'s area: Clifton, Northside, CUF and Corryville (the city\'s 2020 neighbourhoods, CAGIS)',
  'cincinnati-mangel': 'Rabbi Yisroel Mangel\'s own area: the suburbs with Jews by the 2019 Greater Cincinnati Jewish Community Study (Tables 2.6 and 2.7: Amberley/Pleasant Ridge, Blue Ash/Montgomery, Evendale/North Central, Kenwood/Indian Hill, Mariemont, Wyoming/Finneytown, Anderson, Milford, and Loveland but its Warren County part), from CAGIS\'s town lines (Regional Cities And Townships), the holes between them filled, less the city; with Roselawn (owner, Dec 29) and the city\'s Mt. Washington and California loop by Anderson',
  'cincinnati-north': 'Rabbi Yosef Kalmanson\'s area, "the Northern Suburbs": the 2019 Greater Cincinnati Jewish Community Study\'s Mason (Mason, Deerfield Township), West Chester/Fairfield and Loveland\'s Warren County part (Tables 2.6 and 2.7), and Liberty Township between them, from CAGIS\'s town lines (Regional Cities And Townships), less Mangel\'s',
};
for (const [i, a] of AREAS.entries()) {
  const ind = new Float32Array(n); for (let k = 0; k < n; k++) ind[k] = label[k] === i + 1 ? 1 : 0;
  const f = blur(ind, 1, 1);
  let ps = contours().size([nx, ny]).thresholds([0.5])(Array.from(f))[0].coordinates.map((p) => p.map((r) => r.map(toLL)));
  ps = simp(ps).filter((p) => area([p]) > (a.extra ? 0.5 : 1));
  let mine = 0, kept = 0; for (let k = 0; k < n; k++) if (own[k] === i + 1) { mine++; if (label[k] === i + 1) kept++; }
  const keptLand = kept / mine;
  console.log(`${a.id}: ${ps.length} piece(s), ${area(ps).toFixed(1)} km², ${(100 * keptLand).toFixed(1)}% of its own land, ${ps.reduce((t, p) => t + p.reduce((u, r) => u + r.length, 0), 0)} points`);
  fs.writeFileSync(path.join(ROOT, 'data', 'shapes', `${a.file || a.id}.geojson`), JSON.stringify({ type: 'FeatureCollection',
    about: `${ABOUT[a.id]}; its steps taken out, worked out with the other Cincinnati areas so they meet with no gap (scripts/cincinnati-areas.cjs)${a.extra ? '; it reaches over the river into Kentucky, which scripts/build-sub.mjs cuts off at the state line' : ''}`,
    features: [{ type: 'Feature', properties: { name: a.id }, geometry: { type: 'MultiPolygon', coordinates: ps } }] }) + '\n');
}
// (the houses each must hold)
const shp = (id) => read(path.join(ROOT, 'data', 'shapes', `${id}.geojson`)).features[0].geometry.coordinates;
const holds = (id, p) => shp(id).some((poly) => inRing(p, poly[0]) && !poly.slice(1).some((h) => inRing(p, h)));
console.log('Gourarie', holds('cincinnati-city', [-84.45788, 39.16291]), 'Creeger', holds('cincinnati-uc', [-84.5222, 39.1342]), 'Mangel', holds('cincinnati-mangel', [-84.401, 39.2256]), 'Kalmanson', holds('cincinnati-north', [-84.3185, 39.329]));
