// Place names as a Lubavitcher writes them in English (owner, Dec 29, on a card titled "Safed": "Tzfas ... Basics of
// Judaism. Also Teveria. Think of what else as well"). The data keeps the spellings it came with (chabad.org's, the
// atlas's): they are its keys, and the Hebrew is looked up by them. Each page puts these in their place as it loads,
// for what it shows; the old spellings still find the place in a search.
// IL: only for a place in Eretz Yisroel (there's a Hebron in Connecticut). ANY: anywhere.
(() => {
  const IL = { Safed: 'Tzfas', Tiberias: 'Teveria', Jerusalem: 'Yerushalayim', Hebron: 'Chevron', Acre: 'Akko' };
  const ANY = { 'Land of Israel': 'Eretz Yisroel' };
  const esc = (t) => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const ilWords = new RegExp(`\\b(${Object.keys(IL).map(esc).join('|')})\\b`, 'g');
  const anyWords = new RegExp(`\\b(${Object.keys(ANY).map(esc).join('|')})\\b`, 'g');
  const BACK = {};
  for (const [a, b] of Object.entries({ ...IL, ...ANY })) BACK[b] = a;
  const backWords = new RegExp(`\\b(${Object.keys(BACK).map(esc).join('|')})\\b`, 'g');
  // Eretz Yisroel, roughly (Eilat to the Golan; Judea and Samaria is Israel)
  const inIL = (lon, lat) => lon > 34.2 && lon < 35.95 && lat > 29.45 && lat < 33.35;
  // a name, a city or a line in the Lubavitcher spelling; il: the place is in Eretz Yisroel
  const fix = (s, il) => (typeof s !== 'string' || !s ? s : (il ? s.replace(ilWords, (m) => IL[m]) : s).replace(anyWords, (m) => ANY[m]));
  // the old spellings of the new ones in a text (for searches)
  const old = (s) => (typeof s !== 'string' || !s ? '' : (s.match(backWords) || []).map((m) => BACK[m]).join(' '));
  // a list keyed by English names (the Hebrew's cities and centers): the new spellings as keys too
  const alias = (obj) => {
    if (obj && typeof obj === 'object') for (const k of Object.keys(obj)) { const k2 = fix(k, true); if (k2 !== k && !(k2 in obj)) obj[k2] = obj[k]; }
    return obj;
  };
  window.LUB = { fix, old, alias, inIL, IL, ANY };
})();
