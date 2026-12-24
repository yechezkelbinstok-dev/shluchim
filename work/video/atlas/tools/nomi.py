import json,time,urllib.request,urllib.parse,os
F='osmraion/n.json'; o=dict(json.load(open(F))) if os.path.exists(F) else {}
for q in ['Велижский','Руднянский','Монастырщинский','Хиславичский','Шумячский','Ершичский']+['Усвятский','Невельский','Себежский','Пустошкинский']:
    if q in o: continue
    v=q+' муниципальный округ, '+('Псковская' if q in('Усвятский','Невельский','Себежский','Пустошкинский') else 'Смоленская')+' область'
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode({'q':v,'format':'json','polygon_geojson':1,'limit':3})
    try: r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'shetachim-map-build/1.0'}),timeout=20))
    except Exception as e: print(q,e); time.sleep(6); continue
    ok=next((e for e in r if e['geojson']['type'] in('Polygon','MultiPolygon')),None); print(q, ok and ok['display_name'][:50])
    if ok: o[q]=ok['geojson']; json.dump(o,open(F,'w'))
    time.sleep(4)
