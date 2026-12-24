cd /tmp/claude-0/s/744041121381/scratchpad
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do for u in https://overpass.private.coffee/api/interpreter https://overpass.kumi.systems/api/interpreter https://maps.mail.ru/osm/tools/overpass/api/interpreter; do
curl -sS -m 90 -A "shetachim-map-build/1.0" "$u" --data-urlencode 'data=[out:json][timeout:80];way["railway"~"^(rail|disused|abandoned|razed)$"](39.1,-8.2,39.6,-7.1);out geom;' -o rail/caceres.json -w "$u %{http_code} %{size_download}\n"
if python3 -I -c "import json;d=json.load(open('rail/caceres.json'));assert len(d['elements'])>5;print(len(d['elements']))" 2>/dev/null; then echo GOT; exit; fi; sleep 45; done; done; echo GAVEUP
