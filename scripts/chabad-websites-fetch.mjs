// Each center's own website from chabad.org (owner, Dec 25: "I want to add a button that goes straight to that Chabad
// House website. So I believe the data you have from Chabad.org should include websites. If it doesn't, you can scrape
// that data"): the `url` of /api/v2/chabadorg/centers/<id>, which the locator export (data/raw/chabad-centers.json)
// leaves out. One request per center, a few side by side, slowing down when the site pushes back, as
// scripts/chabad-personnel-fetch.mjs does.
//   node scripts/chabad-websites-fetch.mjs        -> data/raw/chabad-websites.json (resumes if it isn't complete)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const at = (...p) => path.join(ROOT, ...p);
const API = 'https://www.chabad.org/api/v2/chabadorg/centers';
const Q = 'format=jsonapi&lang=en';
const PARALLEL = 4;
const OUT = at('data', 'raw', 'chabad-websites.json');

const ids = JSON.parse(fs.readFileSync(at('data', 'raw', 'chabad-centers.json'), 'utf8')).data.map((c) => String(c.id));
const prev = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : null;
const S = {
  startedAt: prev?.meta?.startedAt || new Date().toISOString(),
  websites: prev?.websites || {},
  done: new Set(prev?.meta?.complete ? [] : prev?.meta?.doneIds || []),
  errors: [],
  stats: { requests: 0, rateLimited: 0 },
};
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let pause = 0;

function save(complete) {
  const sorted = Object.fromEntries(Object.entries(S.websites).sort((a, b) => +a[0] - +b[0]));
  const out = {
    meta: {
      source: 'chabad.org /api/v2/chabadorg/centers/<id>, attributes.url (the center\'s own website, as chabad.org lists it)',
      collector: 'node scripts/chabad-websites-fetch.mjs',
      startedAt: S.startedAt,
      savedAt: new Date().toISOString(),
      complete,
      total: ids.length,
      done: S.done.size,
      stats: { ...S.stats, withWebsite: Object.keys(S.websites).length },
      errors: S.errors,
      ...(complete ? {} : { doneIds: [...S.done] }),
    },
    websites: sorted,
  };
  fs.writeFileSync(OUT, `${JSON.stringify(out, null, 1)}\n`);
}

// the site as chabad.org gives it ("ChabadCentralBrooklyn.com"), as a link: https:// where it has no scheme
function website(json) {
  const a = json && json.data && json.data.attributes;
  let u = a && typeof a.url === 'string' ? a.url.trim() : '';
  if (!u || /\s/.test(u)) return null;
  if (!/^https?:\/\//i.test(u)) u = `https://${u.replace(/^\/+/, '')}`;
  let x; try { x = new URL(u); } catch { return null; }
  if (!x.hostname.includes('.')) return null;
  return x.pathname === '/' && !x.search && !x.hash ? x.origin : x.href;
}

async function getJSON(url) {
  for (let attempt = 1; attempt <= 6; attempt++) {
    while (pause > Date.now()) await sleep(pause - Date.now());
    S.stats.requests++;
    let res, body;
    try {
      res = await fetch(url, { headers: { accept: 'application/vnd.api+json' } });
      body = await res.text();
    } catch (e) {
      await sleep(3000 * attempt);
      continue;
    }
    if (res.ok) { try { return JSON.parse(body); } catch { /* challenge page */ } }
    if (res.status === 404 || res.status === 400 || res.status === 204) return null; // (204: chabad.org has no record for it)
    S.stats.rateLimited++;
    const wait = (Number(res.headers.get('retry-after')) || 15 * attempt) * 1000;
    console.warn(`  ${res.status} on ${url}: pausing ${wait / 1000}s`);
    pause = Math.max(pause, Date.now() + wait);
  }
  return undefined;
}

const todo = ids.filter((id) => !S.done.has(id));
console.log(`${ids.length} centers, ${todo.length} to fetch`);
let i = 0, n = 0;
const t0 = Date.now();
await Promise.all(Array.from({ length: PARALLEL }, async () => {
  while (i < todo.length) {
    const id = todo[i++];
    const json = await getJSON(`${API}/${id}?${Q}`);
    if (json === undefined) S.errors.push(id);
    else {
      const w = website(json);
      if (w) S.websites[id] = w;
      S.done.add(id);
    }
    if (++n % 100 === 0) {
      save(false);
      console.log(`${S.done.size}/${ids.length} (${Object.keys(S.websites).length} with a website): ${((Date.now() - t0) / 60000).toFixed(1)} min`);
    }
  }
}));
save(S.done.size === ids.length);
console.log(`done: ${S.done.size}/${ids.length}, ${Object.keys(S.websites).length} with a website, ${S.errors.length} errors`);
