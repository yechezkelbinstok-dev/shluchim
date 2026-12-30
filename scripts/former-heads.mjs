// Former head shluchim, for the main map's shetach cards: web/data/former-heads.json, from the heads of
// data/shetach-history.json (the US and Canada) and data/world-shetach-history.json (the rest). Owner, Dec 27: "maybe you
// should actually show former heads. But like proper former heads. Like ... his father ran it for a long, long time. So
// you showed who used to run it ... And then you can optionally show politics under him".
// Proper ones only: one man (or his wife after him, Morocco) who headed the shetach, not a family, a vaad or a hanholo,
// not one the history marks with a role (a rav or a yeshiva's director, not a head shliach: Quebec's Kramer), and not
// Crown Heights (the Rebbeim). The shetach's head now (data/shetachim.json) and anyone after him are left out.
// Each: { name, he, from, to }, oldest first; "to" is the next head's "from" (blank where it isn't known).
import { readFileSync, writeFileSync } from 'node:fs';

const read = (p) => JSON.parse(readFileSync(new URL(`../${p}`, import.meta.url)));
const heads = { ...read('data/shetach-history.json').heads, ...read('data/world-shetach-history.json').heads };
const shetachim = read('web/data/shetachim.json');
const byId = new Map((Array.isArray(shetachim) ? shetachim : shetachim.shetachim).map((s) => [s.id, s]));
const NOT_A_MAN = /family$|^Hanholo|^Vaad|^The Rebbe$|^The Frierdiker Rebbe$|council|committee/i;
const flat = (n) => String(n || '').toLowerCase().replace(/^(rabbi|reb|rebbetzin) /, '').replace(/[^a-z ]/g, '');
// the same man under two spellings (Avremel / Avrohom Gurary, Yossel / Yosef Yitzchak Aharonov): the last name, and the
// first name or its nickname (not just its first letter: Moshe and Mendy Herson are father and son)
const NICK = { avremel: 'avraham', avrohom: 'avraham', avraham: 'avraham', abraham: 'avraham', yosel: 'yosef', yossel: 'yosef',
  yossi: 'yosef', yosef: 'yosef', joseph: 'yosef', benjy: 'bentzion', bentzion: 'bentzion', mendy: 'menachem', mendel: 'menachem',
  menachem: 'menachem', yisroel: 'yisrael', yisrael: 'yisrael', yankel: 'yaakov', yaakov: 'yaakov', nosson: 'noson', noson: 'noson',
  nussi: 'noson', yoske: 'yosef', shimke: 'shimon', shimon: 'shimon', shmuel: 'shmuel', shmulik: 'shmuel', zushe: 'zushe', zalman: 'zalman', berel: 'dovber', dovber: 'dovber',
  leibel: 'leib', leib: 'leib', yitzchak: 'yitzchak', yitzchok: 'yitzchak', itche: 'yitzchak', chaim: 'chaim', boruch: 'boruch',
  shlomo: 'shlomo' };
const key = (w) => NICK[w] || w;
const same = (a, b) => { const x = flat(a).split(' '), y = flat(b).split(' ');
  if (x.join(' ') === y.join(' ')) return true;
  if (x[x.length - 1] !== y[y.length - 1]) return false;
  // "Boruch Shlomo Cunin" and "Shlomo Cunin": any first name of the one among the other's
  const fx = x.slice(0, -1).map(key), fy = y.slice(0, -1).map(key);
  return fx.some((w) => fy.includes(w)); };

// a name the history has no Hebrew for, from the site's lists of first and last names (Simcha Werner: שמחה ורנר)
const FIRST = read('data/hebrew/first-names.json'), LAST = read('data/hebrew/last-names.json');
const heOf = (n) => { const w = n.split(' '), l = LAST[w[w.length - 1]], f = w.slice(0, -1).map((x) => FIRST[x]);
  return l && f.every(Boolean) ? [...f, l].join(' ') : ''; };
// the year he stopped, where the next head's start isn't known but the history's note has his passing ("Head shliach
// until his passing on 17 Sivan 5774 (15 June 2014 ...)": Sudak)
const endOf = (h) => { const m = /until his passing[^.]*?\b(1[89]\d\d|20\d\d)\b/.exec(h.note || ''); return m ? m[1] : ''; };
const out = {};
for (const [id, list] of Object.entries(heads)) {
  const s = byId.get(id);
  if (!s || !s.headShliach || id === 'crown-heights') continue;
  const now = String(s.headShliach || '').split(/;\s*|\s+&\s+/);
  const at = list.findIndex((h) => now.some((n) => same(h.head, n)));
  if (at < 0) console.log(`(${id}: its head now, ${s.headShliach}, is not in the history; all its heads there are former)`);
  const before = at < 0 ? list : list.slice(0, at);
  const rows = before.map((h, i) => ({ h, next: list[list.indexOf(h) + 1] }))
    .filter(({ h }) => !h.role && !NOT_A_MAN.test(h.head))
    .map(({ h, next }) => ({ name: h.head, he: h.he || heOf(h.head), from: h.from || '', to: (next && next.from) || endOf(h) }));
  if (rows.length) out[id] = rows;
}
writeFileSync(new URL('../web/data/former-heads.json', import.meta.url), `${JSON.stringify(out)}\n`);
console.log(`web/data/former-heads.json: ${Object.values(out).flat().length} former heads in ${Object.keys(out).length} shetachim`);
for (const [id, r] of Object.entries(out)) console.log(id.padEnd(22), r.map((x) => `${x.name} (${x.he}) ${x.from}–${x.to}`).join(' | '), '|| now', byId.get(id).headShliach);
