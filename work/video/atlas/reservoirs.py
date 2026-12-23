# Reservoirs (Wikidata, CC0), so that prep.py can leave the lakes dammed in modern times off the old maps:  python3 -I reservoirs.py OUT.json W S E N
import sys, json, re, urllib.request, urllib.parse
out = sys.argv[1]; W, S, E, N = map(float, sys.argv[2:6])
q = f'''SELECT ?r ?rLabel ?c ?d WHERE {{ SERVICE wikibase:box {{ ?r wdt:P625 ?c . bd:serviceParam wikibase:cornerSouthWest "Point({W} {S})"^^geo:wktLiteral ; wikibase:cornerNorthEast "Point({E} {N})"^^geo:wktLiteral . }}
?r wdt:P31 wd:Q131681 . OPTIONAL {{ ?r wdt:P571 ?d }} SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en,ru,de,pl" }} }}'''
o = json.load(urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql?format=json&query=' + urllib.parse.quote(q), headers={'User-Agent': 'shetachim-map-build/1.0'}), timeout=80)); R = []
for b in o['results']['bindings']:
    m = re.match(r'Point\(([-\d.]+) ([-\d.]+)\)', b['c']['value'])
    if m: R.append([float(m[1]), float(m[2]), b['rLabel']['value'], b.get('d', {}).get('value', '')[:4]])
json.dump(R, open(out, 'w'), ensure_ascii=False); print(len(R), R[:3])
