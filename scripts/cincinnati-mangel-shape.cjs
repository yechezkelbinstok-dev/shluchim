// Run: node scripts/cincinnati-mangel-shape.cjs <folder with towns.geojson (CAGIS Countywide_Layers/IdentifyLayers/MapServer/12, as GeoJSON)> "AMBERLEY VILLAGE,GOLF MANOR,BLUE ASH,MONTGOMERY,SYCAMORE TOWNSHIP" 1.2 0.7
// Mangel's suburbs, rounded: the picked towns with the city beside them as a grid, notches closed (r1), spikes opened
// (r2), lightly blurred and traced; then less the city exactly, so it meets Gourarie's and Creeger's areas on their line
const fs = require('fs'), path = require('path');
const R = '/home/user/shluchim/node_modules/';
const pc = require(R + 'polygon-clipping'), simplify = require(R + 'simplify-js'), { contours } = require(R + 'd3-contour');
const [dir, pickArg, r1s, r2s] = process.argv.slice(2), PICK = pickArg.split(','), r1 = +r1s, r2 = +r2s;
const T = JSON.parse(fs.readFileSync(path.join(dir, 'towns.geojson'), 'utf8')).features.filter((f) => f.geometry && f.properties.COUNTYNAME === 'HAMILTON');
const polys = (g) => (g.type === 'Polygon' ? [g.coordinates] : g.coordinates);
const shape = (n) => JSON.parse(fs.readFileSync(`/home/user/shluchim/data/shapes/${n}.geojson`, 'utf8')).features[0].geometry.coordinates;
const lat0 = 39.2, lon0 = -84.42, kx = 111.32 * Math.cos((lat0 * Math.PI) / 180), ky = 110.57;
const area = (ps) => ps.reduce((a, p) => a + p.reduce((b, r, i) => { let s = 0; for (let j = 0; j < r.length - 1; j++) s += r[j][0] * r[j + 1][1] - r[j + 1][0] * r[j][1]; return b + (i ? -1 : 1) * Math.abs(s / 2); }, 0), 0) * kx * ky;
let M = pc.union(...T.filter((f) => PICK.includes(f.properties.BND_NAME)).flatMap((f) => polys(f.geometry)).map((p) => [p]));
M = pc.union(...M.map((p) => [[p[0]]])); // (holes filled)
const C = pc.union(shape('cincinnati-city'), shape('cincinnati-uc'));
// the grid: 50 m cells over the towns, 4 km round
const cell = 0.05, xs = M.flatMap((p) => p[0].map((q) => (q[0] - lon0) * kx)), ys = M.flatMap((p) => p[0].map((q) => (q[1] - lat0) * ky));
const X0 = Math.min(...xs) - 4, Y0 = Math.min(...ys) - 4, nx = Math.ceil((Math.max(...xs) + 4 - X0) / cell), ny = Math.ceil((Math.max(...ys) + 4 - Y0) / cell), n = nx * ny;
const fill = (ps) => { const m = new Uint8Array(n), rows = Array.from({ length: ny }, () => []);
  for (const p of ps) for (const ring of p) { const pts = ring.map(([lon, lat]) => [((lon - lon0) * kx - X0) / cell, ((lat - lat0) * ky - Y0) / cell]);
    for (let a = 0, b = pts.length - 1; a < pts.length; b = a++) { const [xa, ya] = pts[a], [xb, yb] = pts[b]; if (ya === yb) continue;
      for (let j = Math.max(0, Math.ceil(Math.min(ya, yb))); j < Math.min(ny, Math.ceil(Math.max(ya, yb))); j++) rows[j].push(xa + ((j - ya) * (xb - xa)) / (yb - ya)); } }
  for (let j = 0; j < ny; j++) { const xr = rows[j].sort((p, q) => p - q); for (let t = 0; t + 1 < xr.length; t += 2) for (let i = Math.max(0, Math.ceil(xr[t])); i <= Math.min(nx - 1, Math.floor(xr[t + 1])); i++) m[j * nx + i] = 1; }
  return m; };
// distance (km) to the nearest cell that's on (chamfer 3-4)
const dist = (on) => { const d = new Float64Array(n); for (let k = 0; k < n; k++) d[k] = on[k] ? 0 : 1e9;
  const a = 1, b = Math.SQRT2;
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const k = j * nx + i; let v = d[k];
    if (i > 0) v = Math.min(v, d[k - 1] + a); if (j > 0) { v = Math.min(v, d[k - nx] + a); if (i > 0) v = Math.min(v, d[k - nx - 1] + b); if (i < nx - 1) v = Math.min(v, d[k - nx + 1] + b); } d[k] = v; }
  for (let j = ny - 1; j >= 0; j--) for (let i = nx - 1; i >= 0; i--) { const k = j * nx + i; let v = d[k];
    if (i < nx - 1) v = Math.min(v, d[k + 1] + a); if (j < ny - 1) { v = Math.min(v, d[k + nx] + a); if (i < nx - 1) v = Math.min(v, d[k + nx + 1] + b); if (i > 0) v = Math.min(v, d[k + nx - 1] + b); } d[k] = v; }
  for (let k = 0; k < n; k++) d[k] *= cell; return d; };
const grow = (m, r) => { const d = dist(m), o = new Uint8Array(n); for (let k = 0; k < n; k++) o[k] = d[k] <= r ? 1 : 0; return o; };
const shrink = (m, r) => { const inv = new Uint8Array(n); for (let k = 0; k < n; k++) inv[k] = m[k] ? 0 : 1; const d = dist(inv), o = new Uint8Array(n); for (let k = 0; k < n; k++) o[k] = d[k] > r ? 1 : 0; return o; };
const mM = fill(M), mC = fill(C), both = new Uint8Array(n); for (let k = 0; k < n; k++) both[k] = mM[k] || mC[k] ? 1 : 0;
// (rounded on their own: with the city in it, the gap between two arms of the city round Silverton was filled too)
let g = shrink(grow(mM, r1), r1); // notches closed
g = grow(shrink(g, r2), r2); // spikes off
// (the suburbs alone, 100 m wider, traced, then cut at the city's exact line: traced with the city, a thin band ran along
// its line beyond where the suburbs meet it)
// (and where they meet the city, their own land as it is, so the rounding leaves no gap between them and the city)
const nearC = grow(mC, 0.4);
for (let k = 0; k < n; k++) { if (mM[k] && nearC[k]) g[k] = 1; if (mC[k]) g[k] = 0; }
g = grow(g, 0.1);
let f = new Float64Array(n); for (let k = 0; k < n; k++) f[k] = g[k];
for (let pass = 0; pass < 3; pass++) { const a = new Float64Array(n), b = new Float64Array(n);
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const k = j * nx + i; a[k] = (f[i > 0 ? k - 1 : k] + f[k] + f[i < nx - 1 ? k + 1 : k]) / 3; }
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const k = j * nx + i; b[k] = (a[j > 0 ? k - nx : k] + a[k] + a[j < ny - 1 ? k + nx : k]) / 3; } f = b; }
const traced = contours().size([nx, ny]).thresholds([0.5])(Array.from(f))[0].coordinates
  .map((p) => p.map((r) => r.map(([x, y]) => [lon0 + (X0 + x * cell) / kx, lat0 + (Y0 + y * cell) / ky])));
let out = pc.difference(traced, C);
out = out.filter((p) => area([p]) > 1).sort((a, b) => area([b]) - area([a])).slice(0, 1);
const simp = (ps) => ps.map((p) => p.map((r) => { const s = simplify(r.map(([x, y]) => ({ x: x * kx, y: y * ky })), 0.01, true).map((q) => [+(q.x / kx).toFixed(5), +(q.y / ky).toFixed(5)]); if (s[0][0] !== s[s.length - 1][0] || s[0][1] !== s[s.length - 1][1]) s.push(s[0]); return s; }).filter((r) => r.length >= 4));
const s = simp(out);
const inRing = (p, r) => { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { const [xi, yi] = r[i], [xj, yj] = r[j]; if ((yi > p[1]) !== (yj > p[1]) && p[0] < ((xj - xi) * (p[1] - yi)) / (yj - yi) + xi) c = !c; } return c; };
const inP = (p) => s.some((poly) => inRing(p, poly[0]) && !poly.slice(1).some((h) => inRing(p, h)));
console.log('area', area(s).toFixed(1), 'km2; town land kept', (area(pc.intersection(s, M)) / area(pc.difference(M, C))).toFixed(3), '; outside the towns', area(pc.difference(s, M)).toFixed(1), 'km2; holes', s[0].length - 1, '; Mangel inside', inP([-84.401, 39.2256]), '; Golf Manor', inP([-84.446, 39.187]), '; Kenwood', inP([-84.368, 39.205]));
const names = PICK.map((x) => x.toLowerCase().replace(/\b\w/g, (c) => c.toUpperCase()));
fs.writeFileSync('/home/user/shluchim/data/shapes/cincinnati-mangel.geojson', JSON.stringify({ type: 'FeatureCollection', about: `Rabbi Yisroel Mangel's own area, the suburbs with Jews: ${names.join(', ')} (CAGIS, Regional Cities And Townships), rounded (notches under ${2 * r1} km closed, spikes under ${2 * r2} km off), less the City of Cincinnati exactly (data/shapes/cincinnati-city.geojson, cincinnati-uc.geojson); made by scripts/cincinnati-mangel-shape.cjs`, features: [{ type: 'Feature', properties: { name: 'cincinnati-mangel' }, geometry: { type: 'MultiPolygon', coordinates: s } }] }) + '\n');
