# Russia ru-04 (Dec 8): Lechaim's archive (lechaim.ru/ARHIV, 1999-2014; its monthly "Новости Федерации еврейских общин",
# "Возрождение" and "Хроника" pages) read for openings. Run once from the repo root.
import json
P = 'data/founding-years.json'; D = json.load(open(P)); C = D['centers']
LC = 'Lechaim (the monthly of the Federation of Jewish Communities, lechaim.ru archive)'
def put(k, note, **f):
    v = C[k]; old = v.get('note', '')
    for a, b in f.items():
        if b is None: v.pop(a, None)
        else: v[a] = b
    v['note'] = note + (' Before: ' + old if old else '')
def add(k, note):
    C[k]['note'] = (C[k].get('note', '') + ' ' + note).strip()
put('249409', f"{LC}, Sept 2000 (Elul 5760, no. 101), FJC news (https://lechaim.ru/ARHIV/101/fede.htm): 'В Хабаровске открыта еврейская школа «Ор Авнер». Первый звонок прозвенел в новой еврейской школе «Ор Авнер», открывшейся в Хабаровске' (the Or Avner school opened in Khabarovsk; the first bell rang), at Birobidzhanskaya St. 2; jewish.ru's copy has 'Первого сентября' (Sept 1). In July 1999 (no. 87) Rabbi Yakov Snetkov, a few months in the city, said a school was planned for the coming school year. HIGH: a report from the time.",
    year=2000, date='2000-09-01', how='news', confidence='high', source='https://lechaim.ru/ARHIV/101/fede.htm')
put('249460', f"{LC}, Jan 2001 (no. 105), FJC news (https://lechaim.ru/ARHIV/105/fede.htm): on Dec 25 2000 Rabbi Berel Lazar 'принял участие в торжественной церемонии открытия нового здания еврейского лицея «Ор-Авнер»' in Novosibirsk (opened the Or Avner lyceum's new building), so the lyceum was running in 2000, as FEOR's city page says ('С 2000 года ... лицей «Ор Авнер»'). HIGH: a report from the time and the federation's own page agree; Rabbi Zaklos's later interview ('1 сентября 2001 года приняли первых учеников') may be about the elementary school (250830). Was 2001 medium (ru-03).",
    year=2000, date=None, how='news', confidence='high', source='https://lechaim.ru/ARHIV/105/fede.htm')
add('250830', f"{LC}, Jan 2001: the lyceum's new building opened Dec 25 2000 (listing 249460, now 2000); this elementary school keeps 2001 from Rabbi Zaklos's 'first pupils Sept 1, 2001'.")
put('118920', f"{LC}, Aug 2001 (no. 112, https://lechaim.ru/ARHIV/112/fede.htm): 'Девять лет назад была открыта в Петербурге ешива «Томхей Тмимим-Любавич». Начав свою деятельность как «подпольный кружок» по изучению Торы в помещении синагоги, сегодня она имеет собственное здание' (the Tomchei Tmimim-Lubavitch yeshiva in Petersburg opened nine years ago, starting as a study circle in the synagogue), so about 1992. This listing is St. Petersburg's only yeshiva listing, a yeshiva for beginners, which fits; that it is this yeshiva is from that, not stated. MEDIUM: counted back.",
    year=1992, how='anniversary', confidence='medium', source='https://lechaim.ru/ARHIV/112/fede.htm', by=None)
add('extra-russia-tula', f"{LC}, Jan 2002 (no. 117): 'Осенью минувшего года в еврейской общине Тулы открылся еврейский центр' (the Tula community's Jewish center opened in autumn 2001, with Rabbi Lazar; no. 116). Range kept: no Chabad rabbi dated before 2012.")
add('2104600', f"{LC}, Jan 2002 (no. 117): 'Всего два года назад с созданием еврейской общины Иванова началось здесь восстановление еврейской жизни' (the Ivanovo community was set up about 2000); no rabbi then, so not used.")
add('118303', f"{LC}, March 1999 (no. 83): 'В этом году на Пурим в Кострому приехал раввин Мойше Тамарин' (Rabbi Tamarin came for Purim 1999), consistent with his visits from 5757.")
json.dump(D, open(P, 'w'), indent=1, ensure_ascii=False); open(P, 'a').write('\n')
print('ok')
