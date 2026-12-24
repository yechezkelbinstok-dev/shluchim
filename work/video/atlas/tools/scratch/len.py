import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas')
import film,json
film.at.Atlas=lambda a:None; film.co.PUSH=[]; film.FRONTS={}; film.Film.plan=lambda s:None
d={**json.load(open('/home/user/shetachim/work/video/atlas/names_plan/part1.json'))['clips'],**json.load(open('/home/user/shetachim/work/video/atlas/names_plan/part2.json'))['clips']}
for c in film.PARTS: F=film.Film(c); print(c,len(F.date),d[c]['n'],flush=True)
