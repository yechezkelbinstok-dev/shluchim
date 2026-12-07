#!/usr/bin/env bash
# Pull everything from veyadata.org (וידעת – a sourced research database and map of Chabad history) into data/veyadata/.
# Owner, Dec 7: "Pull its data into our project ... you can fully scrape it now". Credit the site wherever it's used.
# Run from the repository root:  bash scripts/fetch-veyadata.sh
set -euo pipefail
OUT=data/veyadata; UA="Mozilla/5.0"; mkdir -p "$OUT"/{text,geo,img}
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
curl -sfL -A "$UA" -o "$TMP/index.html" https://veyadata.org/
DATA=$(grep -o 'data-enc="url:[^"]*"' "$TMP/index.html" | sed 's/data-enc="url://;s/"$//')
TEXT=$(grep -o 'data-text="[^"]*"' "$TMP/index.html" | sed 's/data-text="//;s/"$//')
GEOV=$(grep -o "GEOV='[^']*'" "$TMP/index.html" | sed "s/GEOV='//;s/'//")
curl -sfL -A "$UA" "https://veyadata.org/$DATA" | gunzip > "$OUT/data.json"
curl -sfL -A "$UA" "https://veyadata.org/$TEXT" | gunzip > "$OUT/text.json"
for f in events people places routes stories; do curl -sfL -A "$UA" -o "$OUT/text/$f.txt" "https://veyadata.org/text/$f.txt"; sleep 0.3; done
curl -sfL -A "$UA" -o "$OUT/llms.txt" https://veyadata.org/llms.txt
for f in b1880 b1900 b1914 b1920 b1930 b1938 b1945 land lakes rivers coast rivers2; do
  curl -sfL -A "$UA" -o "$OUT/geo/$f.json" "https://veyadata.org/geo/$f.json?v=$GEOV"; sleep 0.3; done
cat "$OUT/data.json" "$OUT/text.json" | grep -o '"img/[a-z0-9]*\.\(webp\|jpg\|jpeg\|png\|gif\)"' | tr -d '"' | sort -u | while read -r p; do
  [ -s "$OUT/$p" ] || { curl -sfL -A "$UA" -o "$OUT/$p" "https://veyadata.org/$p" || echo "missed $p"; sleep 0.25; }; done
date -u +%Y-%m-%dT%H:%MZ > "$OUT/fetched.txt"
python3 -I -c "import json;d=json.load(open('$OUT/data.json'));print({k:len(v) for k,v in d.items() if hasattr(v,'__len__')})"
