// Builds the shapes of the world growth map (web/growth.html):
// - web/data/growth-world-geo.json, today's map: one area per country, the US's states and Canada's provinces each their
//   own (as on the US & Canada growth map), from the main map's world (data/world-all.json, scripts/build-data.mjs). As
//   on the main map's Countries map: occupied Ukraine is Russia's (`as`, owner, Oct 8), Mexico and Australia one country
//   each (owner, Nov 7), and Israel's held ground (Gaza, Lebanon, Syria) a piece of its own that is Israel's (`r` ISR,
//   `held`: drawn a lighter Israel, past a dashed line; `k`, its piece: HELD-GAZA, HELD-LBN, HELD-SYR). `old`: an area
//   the past's map leaves out, drawn as it is today in the years before today's map (Monaco, Greenland...: 1), or until
//   a day (Hong Kong and Macau, until they were China's).
//   Antarctica is left off; islands under 4 km² too, except a country's only land (keep-shapes).
// - web/data/growth-world-past.json, the countries year by year until today's map, from CShapes 2.0, cut to today's
//   land as this map draws it (scripts/build-growth-past.py, which needs shapely and downloads CShapes into .cache/ the
//   first time): `past`, each unit {g, a, b, iso} (g 0: land that was no country's then).
// Run from the repository root:  node scripts/build-growth-geo.mjs   then  python3 -I scripts/build-growth.py
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import mapshaper from 'mapshaper';

const SRC = 'data/world-all.json', OUT = 'web/data/growth-world-geo.json', OUT_PAST = 'web/data/growth-world-past.json';
const RAW = '.cache/growth-past-raw.geojson', SIMPLE = '.cache/growth-past-simple.geojson', PAST = '.cache/growth-past.geojson';
fs.mkdirSync('.cache', { recursive: true });
const out = await mapshaper.applyCommands(
  '-i world.json -filter "country !== \'ATA\'" ' +
  // r: the area that is shaded (a state or province in the US and Canada, else the country); k: its piece on the map
  '-each "r = (country === \'US\' || country === \'CA\') ? state : (as || country), ' +
  'held = state.indexOf(\'HELD-\') === 0 ? 1 : 0, k = held ? state : r, ' +
  'name = country === \'MEX\' ? \'Mexico\' : country === \'AUS\' ? \'Australia\' : as === \'RUS\' ? \'Russia\' : name" ' +
  '-dissolve k copy-fields=r,name,held -simplify 13% keep-shapes -filter-islands min-area=4km2 remove-empty ' +
  '-filter-fields r,name,held,k -rename-layers regions -o out.json format=topojson quantization=60000',
  { 'world.json': fs.readFileSync(SRC, 'utf8') });
const t = JSON.parse(out['out.json']);
for (const g of t.objects.regions.geometries) if (!g.properties.held) { delete g.properties.held; delete g.properties.k; }
fs.writeFileSync(OUT, JSON.stringify(t));
// the past: CShapes' units, simplified with their borders shared, then cut to today's land
execFileSync('python3', ['-I', 'scripts/build-growth-past.py', 'raw'], { stdio: 'inherit' });
const simple = await mapshaper.applyCommands('-i raw.json -simplify 25% keep-shapes -o out.json format=geojson',
  { 'raw.json': fs.readFileSync(RAW, 'utf8') });
fs.writeFileSync(SIMPLE, simple['out.json']);
execFileSync('python3', ['-I', 'scripts/build-growth-past.py', 'cut'], { stdio: 'inherit' });
const past = JSON.parse(fs.readFileSync(PAST, 'utf8'));
for (const g of t.objects.regions.geometries) if (past.old[g.properties.r]) g.properties.old = past.old[g.properties.r];
fs.writeFileSync(OUT, JSON.stringify(t));
// (finer than today's file, so the past's coast stays on today's)
const pout = await mapshaper.applyCommands('-i past.json -rename-layers past -o out.json format=topojson quantization=1000000',
  { 'past.json': JSON.stringify({ type: 'FeatureCollection', features: past.features }) });
const pt = JSON.parse(pout['out.json']);
for (const g of pt.objects.past.geometries) { const p = g.properties; if (!p.b) delete p.b; if (!p.iso) delete p.iso; }
fs.writeFileSync(OUT_PAST, JSON.stringify(pt));
console.log(`${OUT}: ${t.objects.regions.geometries.length} areas, ${t.arcs.length} arcs, ${(fs.statSync(OUT).size / 1024).toFixed(0)} KB`);
console.log(`${OUT_PAST}: ${pt.objects.past.geometries.length} units, ${pt.arcs.length} arcs, ${pt.arcs.reduce((s, a) => s + a.length, 0)} points, ${(fs.statSync(OUT_PAST).size / 1024).toFixed(0)} KB`);
