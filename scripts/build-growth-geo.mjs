// Builds the shapes of the world growth map (web/growth.html), each at two levels of detail: a light file the page
// starts with, and the full detail it loads once the map is zoomed in (owner, Dec 23: "Your whole screw up was the fact
// that you did low poly ... you're gonna do this properly"). The two have the same areas in the same order.
// - web/data/growth-world-geo.json and growth-world-geo-hi.json, today's map: one area per country, the US's states and
//   Canada's provinces each their own (as on the US & Canada growth map), from the main map's world (data/world-all.json,
//   scripts/build-data.mjs), at its detail. As on the main map's Countries map: occupied Ukraine is Russia's (`as`,
//   owner, Oct 8), Mexico and Australia one country each (owner, Nov 7), and Israel's held ground (Gaza, Lebanon, Syria)
//   a piece of its own that is Israel's (`r` ISR, `held`: no line between it and Israel on the page (owner, Dec 24); `k`, its piece:
//   HELD-GAZA, HELD-LBN, HELD-SYR). Antarctica is on it (owner, Dec 23: "why is Antarctica cut out of the bottom of the
//   projection? There's empty space there anyways"). `old`: an area the past's map leaves out, drawn as it is today in
//   the years before today's map (Monaco, Greenland, Antarctica...: 1), or until a day (Hong Kong and Macau, until they
//   were China's). Islands under 4 km² are left off, except a country's only land (keep-shapes).
// - web/data/growth-world-past.json and growth-world-past-hi.json, the countries year by year until today's map
//   (scripts/build-growth-borders.py: CShapes 2.0, and Stanford's month maps of the Nazi occupation, split on today's
//   areas at full detail): `past`, each unit {g, a, b, iso} (g 0: land that was no country's then).
// Run from the repository root:  node scripts/build-growth-geo.mjs   then  python3 -I scripts/build-growth.py
// (it ends by running scripts/join-growth-edges.mjs on the four files)
// The year-by-year borders take about ten minutes; they are made again only when .cache/growth-past.geojson is missing
// or with --borders.
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import mapshaper from 'mapshaper';

const SRC = 'data/world-all.json', REGIONS = '.cache/regions-hi.geojson', PAST = '.cache/growth-past.geojson';
const OUT = 'web/data/growth-world-geo.json', OUT_HI = 'web/data/growth-world-geo-hi.json';
const OUT_PAST = 'web/data/growth-world-past.json', OUT_PAST_HI = 'web/data/growth-world-past-hi.json';
// (the light files: lines within this many meters of the full ones, less than a pixel until the page loads the full ones)
const LIGHT = 'interval=6000';
fs.mkdirSync('.cache', { recursive: true });

// today's areas at full detail
const hi = await mapshaper.applyCommands(
  '-i world.json ' +
  // r: the area that is shaded (a state or province in the US and Canada, else the country); k: its piece on the map
  '-each "r = (country === \'US\' || country === \'CA\') ? state : (as || country), ' +
  'held = state.indexOf(\'HELD-\') === 0 ? 1 : 0, k = held ? state : r, ' +
  'name = country === \'MEX\' ? \'Mexico\' : country === \'AUS\' ? \'Australia\' : as === \'RUS\' ? \'Russia\' : country === \'ATA\' ? \'Antarctica\' : name" ' +
  '-dissolve k copy-fields=r,name,held -filter-islands min-area=4km2 remove-empty ' +
  '-filter-fields r,name,held,k -o out.json format=geojson',
  { 'world.json': fs.readFileSync(SRC, 'utf8') });
fs.writeFileSync(REGIONS, hi['out.json']);

// the past: what held each piece of today's land, year by year
if (process.argv.includes('--borders') || !fs.existsSync(PAST)) execFileSync('python3', ['-I', 'scripts/build-growth-borders.py'], { stdio: 'inherit' });
const past = JSON.parse(fs.readFileSync(PAST, 'utf8'));

async function topo(geojson, layer, simplify, q) {
  const out = await mapshaper.applyCommands(`-i in.json ${simplify ? `-simplify ${simplify} keep-shapes` : ''} -rename-layers ${layer} -o out.json format=topojson quantization=${q}`,
    { 'in.json': geojson });
  return JSON.parse(out['out.json']);
}
const save = (file, t, obj) => {
  for (const g of t.objects[obj].geometries) {
    const p = g.properties;
    if (obj === 'regions') { if (!p.held) { delete p.held; delete p.k; } if (past.old[p.r]) p.old = past.old[p.r]; }
    else { if (!p.b) delete p.b; if (!p.iso) delete p.iso; }
  }
  fs.writeFileSync(file, JSON.stringify(t));
  console.log(`${file}: ${t.objects[obj].geometries.length} ${obj === 'regions' ? 'areas' : 'units'}, ${t.arcs.length} arcs, ${t.arcs.reduce((s, a) => s + a.length, 0)} points, ${(fs.statSync(file).size / 1024).toFixed(0)} KB`);
  return t;
};
const pastJSON = JSON.stringify({ type: 'FeatureCollection', features: past.features });
const files = [
  [OUT, await topo(hi['out.json'], 'regions', LIGHT, 100000), 'regions'],
  [OUT_HI, await topo(hi['out.json'], 'regions', '', 1000000), 'regions'],
  [OUT_PAST, await topo(pastJSON, 'past', LIGHT, 100000), 'past'],
  [OUT_PAST_HI, await topo(pastJSON, 'past', '', 1000000), 'past'],
];
// (the light file and the full one: the same areas, in the same order)
for (const [a, b] of [[0, 1], [2, 3]]) {
  const ga = files[a][1].objects[files[a][2]].geometries, gb = files[b][1].objects[files[b][2]].geometries;
  if (ga.length !== gb.length || ga.some((g, i) => JSON.stringify(g.properties) !== JSON.stringify(gb[i].properties)))
    throw new Error(`${files[a][0]} and ${files[b][0]} differ`);
}
for (const [file, t, obj] of files) save(file, t, obj);
// (a border two areas share made one line in the files, and the light files made again from the full ones: owner,
// Dec 24, "why are borders coming out as not lines but rather broken"; scripts/join-growth-edges.mjs)
const { joinEdges } = await import('./join-growth-edges.mjs');
await joinEdges();
