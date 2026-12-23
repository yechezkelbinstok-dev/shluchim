// Builds web/data/growth-world-geo.json, the shapes of the world growth map (web/growth.html?scope=world): one area per
// country, the US's states and Canada's provinces each their own (as on the US & Canada growth map), from the main
// map's world (data/world-all.json, scripts/build-data.mjs). As on the main map's Countries map: occupied Ukraine is
// Russia's (`as`, owner, Oct 8), Mexico and Australia one country each (owner, Nov 7), and Israel's held ground (Gaza,
// Lebanon, Syria) a piece of its own that is Israel's (`r` ISR, `held`: drawn a lighter Israel, past a dashed line).
// Antarctica is left off; islands under 4 km² too, except a country's only land (keep-shapes).
// Run from the repository root:  node scripts/build-growth-geo.mjs
import fs from 'node:fs';
import mapshaper from 'mapshaper';

const SRC = 'data/world-all.json', OUT = 'web/data/growth-world-geo.json';
const out = await mapshaper.applyCommands(
  '-i world.json -filter "country !== \'ATA\'" ' +
  // r: the area that is shaded (a state or province in the US and Canada, else the country); k: its piece on the map
  '-each "r = (country === \'US\' || country === \'CA\') ? state : (as || country), ' +
  'held = state.indexOf(\'HELD-\') === 0 ? 1 : 0, k = held ? state : r, ' +
  'name = country === \'MEX\' ? \'Mexico\' : country === \'AUS\' ? \'Australia\' : as === \'RUS\' ? \'Russia\' : name" ' +
  '-dissolve k copy-fields=r,name,held -simplify 13% keep-shapes -filter-islands min-area=4km2 remove-empty ' +
  '-filter-fields r,name,held -rename-layers regions -o out.json format=topojson quantization=60000',
  { 'world.json': fs.readFileSync(SRC, 'utf8') });
const text = out['out.json'];
const t = JSON.parse(text);
for (const g of t.objects.regions.geometries) if (!g.properties.held) delete g.properties.held;
fs.writeFileSync(OUT, JSON.stringify(t));
console.log(`${OUT}: ${t.objects.regions.geometries.length} areas, ${t.arcs.length} arcs, ${(fs.statSync(OUT).size / 1024).toFixed(0)} KB`);
