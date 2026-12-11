import json
d=json.load(open('film.json'))
s=d['scenes'][0]; s['pts']=[s['pts'][0],[27.43,49.44,'Mezhibuzh']]; s['cam']=[29.1,52.4,1.15]
for s in d['scenes']: s['heb']=s['heb'].replace('"','״').replace("'",'׳')
json.dump(d,open('film.json','w'),separators=(',',':'),ensure_ascii=False)
open('film_data.js','w').write('const FILM='+json.dumps(d,separators=(',',':'),ensure_ascii=False)+';')
print('patched')
