# When each shliach came to the place he is at, and where he was before (owner: "when he came down on shlichus there / Also maybe
# previous place he was on shlichus"). Three sources, the better first:
#   f: data/founding-years.json, the people it names at a center with the year they came ('from')
#   c: scripts/postings/chabadpedia.py, read by hand from his Chabadpedia article
#   m: therebbesimpact.com's "Shliach / Emissary" records (Merkos's, the site says): .cache/therebbesimpact, by
#      work/founding-years/therebbesimpact-capture.mjs
import json,math,os,re,collections
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
src=open(R+'work/founding-years/shluchim_sent.py').read()
# (the wife's name of the record, too)
src=src.split('\ndef founders')[0].replace("'first': norm(first[0]),","'first': norm(first[0]), 'wife': [norm(w) for w in t[:-1]] if rest else [],"); assert "'wife'" in src
ns={'__file__':R+'work/founding-years/shluchim_sent.py'}; exec(src,ns)
norm,toks,km,year_of=ns['norm'],ns['toks'],ns['km'],ns['year_of']
G=json.load(open(R+'web/data/centers.geojson'))['features']
PT={}; CN={}; MEN=collections.defaultdict(list)
for f in G:
    for c in f['properties']['centers']:
        i=str(c['id']); PT[i]=tuple(f['geometry']['coordinates'][:2]); CN[i]=c
        for p in c.get('personnel') or []: MEN[i].append(p)
def key(s): return norm(re.sub(r'[^A-Za-z ]','',s or '').split()[0]) if re.sub(r'[^A-Za-z ]','',s or '').split() else ''
# the same first name, or one a short form of the other (Yossi and Yosef), as the site's own matching of couples has it
NICK=[set(map(norm,g.split())) for g in ('Yosef Yossi Yosi Yossel Joseph Yoseph Yosse Yossy','Mendel Mendy Menachem Menahem Mendi Mendl Menny','Shmuel Shmuli Shmuly Shmulik Samuel Shmaya Mulli','Levi Leivi','Yitzchak Yitzchok Yitzi Itchie Isaac Yitzhak Itzik Itzhak Yitschak Itche','Zalman Schneur Shneur Zalmen Zalmy Shneor Shnior Shniur Schneor','Chaim Haim Chaym','Yaakov Yankel Yanky Yakov Yankee Jacob Yankie Yaacov','Avraham Avrohom Avremel Avi Avrom Abraham Avromi Avrumi Avremi Abe','Moshe Moishe Moishy Moshy Moishie','Yisroel Yisrael Israel Srulik Sruly Srul Yisrael','Dovid David Dovi Dudi Duddy','Sholom Shalom Sholem Shloimy','Shlomo Shloime Shloimy Solomon Shloma','Berel Dov Dovber Ber Beryl Berl Dovi Duber DovBer Berry','Eliyahu Eli Elya Eliyohu Elie Eliahu','Yehuda Yehudah Leibel Leib Yudi Yehudi Aryeh Arie Leibish Leibl Leiby Label Leibi','Mordechai Motti Mordy Motty Mottel Moti Motel Mordche Mordchai Mottle','Tzvi Hirsh Hershel Hirschel Zvi Hirshy Heshy Tzvika Hirschy','Yehoshua Joshua Shuki Shua Heshy','Binyamin Benny Benjamin Beny','Nochum Nachum Nahum Nochem','Shimon Simon Shimmy','Aharon Aaron Ahron Arele Aron','Pinchas Pinchos Pinny Pini Pinchus Pinhas Pinnie','Meir Meyer Mayer','Yechiel Yehiel Chilik','Uri Uriel','Yechezkel Chezky Chezi Yehezkel','Raphael Refael Rafi Rafael Raphoel','Asher Osher','Ari Aryeh Arie','Menachem Nachum','Mendel Mendy','Boruch Baruch','Eliezer Laizer Leizer Elazar Lazer Eli','Alexander Sender','Yisroel Srulik','Dovber Berel','Ephraim Efraim Efi','Gershon Gershy','Zev Velvel Wolf Zeev Ze','Shraga Feivel Feivish','Chanoch Hanoch Chanochy','Naftali Naftoli Tuli','Michoel Michael Michoel Michel Mikhoel','Noson Nosson Natan Nathan','Yona Yonah Jonah','Sholom Sholem','Bentzion Bentzi Ben Benzion Bentzy','Yerachmiel Rachmiel','Peretz Perets','Mendel Menachem','Tuvia Tevi','Nissim Nissan','Reuven Ruvi Reuben Ruven','Shaya Yeshaya Yeshayahu Isaiah Shaye','Akiva Kiva Akiva')]
def one(a,b): return a==b or any(a in g and b in g for g in NICK) or min(len(a),len(b))>3 and (a.startswith(b) or b.startswith(a))
def first(p): return [norm(w) for w in re.findall(r"[A-Za-z']+",p['firstName'] or '')]
def is_(p,fs,sur):
    a=norm(re.sub(r'[^A-Za-z]','',(p['lastName'] or ''))); b=norm(re.sub(r'[^A-Za-z]','',sur))
    if a!=b or not a: return 0
    F=first(p); f2=[norm(w) for w in fs if len(w)>1]
    if not F or not f2: return 0
    if F==f2: return 3
    if one(F[0],f2[0]): return 2
    # (Shmuel Mendel and Mendel, Yosef Yitzchok and Yitzchok)
    return 1 if any(x==y for x in F for y in f2) else 0
def founders():
    E=json.load(open(R+'data/founding-years.json'))['centers']; out={}
    for i,e in E.items():
        for q in e.get('people') or []:
            y=year_of(q.get('from'))
            t=toks(q.get('name'))
            if not y or len(t)<2: continue
            c=[(is_(p,t[:-1],t[-1]),k) for k,p in enumerate(MEN.get(i,()))]; m=max(c,default=(0,0))
            if m[0]>=2 and sum(x[0]==m[0] for x in c)==1: out[i,m[1]]=(y,str(q.get('from')),e.get('confidence'),e.get('how'),e.get('year'))
    return out
def merkos():
    M=ns['merkos'](); 
    d=collections.defaultdict(list)
    for r in M: d[r['sur']].append(r)
    return d
if __name__=='__main__':
    F=founders(); M=merkos(); T=sum(len(v) for v in MEN.values())
    men=[(i,k,p) for i,v in MEN.items() for k,p in enumerate(v) if not p.get('isDeceased')]
    print('people',T,'by the founding years',len(F),'merkos records',sum(map(len,M.values())))
    near=collections.Counter(); ex=[]
    for i,k,p in men:
        s=norm(re.sub(r'[^A-Za-z]','',(p['lastName'] or ''))); rs=[r for r in M.get(s,()) if km(r['pt'],PT[i])<40 and is_(p,r['name'].split()[:-1],r['name'].split()[-1])>=2]
        near[len({r['y'] for r in rs})]+=1
    print(near)
    # agreement of the two where both have him
    c=collections.Counter(); far=[]
    for (i,k),(y,*_) in F.items():
        p=MEN[i][k]; s=norm(re.sub(r'[^A-Za-z]','',p['lastName'])); rs={r['y'] for r in M.get(s,()) if km(r['pt'],PT[i])<40 and is_(p,r['name'].split()[:-1],r['name'].split()[-1])>=2}
        if len(rs)==1: d=min(rs)-y; c[max(-6,min(6,d))]+=1
    print('merkos minus ours',sorted(c.items()))
    # the same full name in two places
    by=collections.defaultdict(set)
    for v in M.values():
        for r in v: by[r['name']].add((r['y'],r['pt']))
    two={n:sorted(v) for n,v in by.items() if len(v)>1}; print('names with two records',len(two)); print(list(two.items())[:14])
