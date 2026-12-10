# Dec 10, owner: "put them on low." The 9 one-listing countries apply2.py raised from low to medium because the roll call
# agreed go back to low: the roll call gives the country's year, not a particular center's. python3 -I ...apply4.py
import json
path = 'data/founding-years.json'
data = json.load(open(path, encoding='utf-8')); C = data['centers']
OLD = " The country's one listing; with the roll call agreeing, medium."
NEW = (" The country's one listing. Kept low (owner, Dec 10): the roll call gives the country's year, not this center's.")
for i in ('279285', '3849544', '1949364', '118650', '660981', '3059640', '4462618', '3101617', '4235761'):
    c = C[i]
    if OLD in c['note']:
        c['note'] = c['note'].replace(OLD, NEW); c['confidence'] = 'low'; print(i, c['name'], c['year'], 'low')
open(path, 'w', encoding='utf-8').write(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
