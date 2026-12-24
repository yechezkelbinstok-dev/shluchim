import sys,json,urllib.request,urllib.parse,collections
n,b=sys.argv[1],sys.argv[2]
q=f'[out:json][timeout:50];way["railway"~"^(rail|abandoned|razed|disused)$"]({b});out tags center;'
o=json.load(urllib.request.urlopen(urllib.request.Request('https://overpass-api.openhistoricalmap.org/api/interpreter',data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'shetachim-map-build/1.0'}),timeout=55))
E=o['elements']; print(n,len(E),'dated',sum('start_date' in e['tags'] for e in E),[e['tags'].get('name','')+' '+e['tags'].get('start_date','') for e in E if e['tags'].get('name')][:6])
