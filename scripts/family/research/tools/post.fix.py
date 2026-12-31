import re
s=open('all.out').read().split('\n'); s=[l for l in s if not l.startswith('!!')]
M={'#38694':'tz_m','#38695':'tz_c','#38493':'df_sarah','#39515':'gur_lecannet','#38737':'[m:4537390|Shmuel Deutsch>w:הינדא דייטש]','#39540':'[m:174317|Chaim Leib Hildeshaim>k:מענדל הילדסהיים>w:מוסיא חנה>f]'}
s=[re.sub(r'#\d{5}',lambda m:M.get(m[0],m[0]),l) for l in s]
u=next(i for i,l in enumerate(s) if 'סרברנסקי] unwed' in l); assert ' husb Yosef Shmuel' in s[u+1]; s[u],s[u+1]=s[u+1],s[u]
t=next(i for i,l in enumerate(s) if l.startswith('== leider-pb'))
s[t:t]=['== tiefenbrun-yossi | Yosef Yitzchok, son of Reb Elozor Kalman of London, passed away 22 Cheshvan 5769 (his family, for the Sefer Torah in his memory) | https://fundrazr.com/campaigns/8DWnc','[a:אלעזר קלמן טיפנברון>k:יוסף יצחק טיפנברון] : ; d 22 Cheshvan 5769']
open('joins.txt','w').write('\n'.join(s).strip()+'\n')
