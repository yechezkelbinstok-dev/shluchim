# rules over cands.json -> decide.json (use / skip with the reason); hand overrides come later in build.py
import json, re, sys, unicodedata, collections, math
D=sys.argv[1]; R='.'
C=json.load(open(D+'/cands.json'))
asc=lambda s: unicodedata.normalize('NFKD', s or '').encode('ascii','ignore').decode().lower()
stop=set(('chabad jabad habad the jewish judaica center centre centro house lubavitch lubavitz and for rabbi of at in on a an inc community '
          'synagogue shul congregation new beit bait beis bet beth bais casa maison del de la le les des du el los las di und der das centre '
          'communaute communautaire association loubavitch beth habad jeunesse sur saint sainte sous rue avenue place centre gan israel camp'.split()))
def words(s):
    s=re.sub(r'(\d+)\s*(?:e|eme|er|th|st|nd|rd|e\b)\b',r'\1',asc(s))
    return set(w for w in re.findall(r'[a-z]{3,}|\d+', s) if w not in stop)
TYPEW=set('shul synagogue congregation cong mikvah mikveh mikve camp school academy preschool yeshiva yeshivas mesivta kollel kolel colel teen cteen friendship student campus israeli russian creche gan ecole cheder heder talmud seminary'.split())
tw=lambda s: set(re.findall(r'[a-z]{3,}', asc(s))) & TYPEW
HOUSE_T={None,'Chabad House','Israeli Center','Campus Chabad House','Jewish Community Center','Russian Jewry Center','Synagogue','Chabad on Campus','Outreach Center'}
NOT_HOUSE=re.compile(r'mikv|school|preschool|\bgan\b|ecole|école|creche|crèche|nursery|kindergarten|jardin|daycare|day care|camp\b|kollel|colel|yeshiv|cheder|heder|talmud|seminar|store|épicerie|epicerie|kosher|library|friendship|cteen|teen|hebrew school|academy|mesivta|kitchen|soup|bikur',re.I)
FED=re.compile(r'Centre Siège|Headquarters|Hdqts|Regional|Federation|Merkos|Chabad Lubavitch of [A-Z][a-z]+$',re.I)
G=json.load(open(R+'/web/data/centers.geojson')); fy=json.load(open(R+'/data/founding-years.json'))['centers']
samename=collections.Counter(); sameexact=collections.Counter()
for f in G['features']:
    lon,lat=f['geometry']['coordinates'][:2]
    for c in f['properties'].get('centers') or []:
        w=frozenset(words(c.get('name'))); samename[(w, c.get('city'))]+=1; sameexact[(asc(c.get('name')), c.get('city'))]+=1
def limit(o):
    if o['conf']=='by2004': return 2004, 'it was on chabad.org by 2004'
    if o['conf']=='range':
        b=o.get('by'); return (int(str(b)[:4]), f"it existed by {str(b)[:4]}") if b else (None,'')
    if o['conf']=='low-listing' and o['year']: return o['year'], f"its listing ({o['year']}) shows it existed by then"
    if o.get('listed'): return int(o['listed'][:4]), f"listed on chabad.org {o['listed'][:7]}"
    return None, ''
cenpick={}
def cen_of(o):
    w=words(o['name'])
    # one-word names need the record within 3 km, or (the owner's one-to-one rule) its exact title in a town with this one listing
    cen=[c for c in o['cen'] if words(c['title'])==w and w and (len(w)>=2 or c['km']<3 or (asc(c['title'])==asc(o['name']) and o['town_listings']==1))
         and tw(c['title'])==tw(o['name']) and c['km']<15]
    # two listings with the same words: the record's exact title can still pick one (St-Geneviève-des-Bois)
    exact=[c for c in cen if asc(c['title'])==asc(o['name'])] if sameexact[(asc(o['name']),o['city'])]==1 else []
    return cen, exact
for o in C:
    cen,exact=cen_of(o)
    if exact and len({c['year'] for c in exact})==1: cenpick[o['id']]=exact[0]['year']
    elif cen and samename[(frozenset(words(o['name'])),o['city'])]==1 and len({c['year'] for c in cen})==1: cenpick[o['id']]=cen[0]['year']
res=[]
for o in C:
    lim,limwhy=limit(o); after=int(str(o['after'])[:4]) if o.get('after') else None
    ok_y=lambda y: y and y<2026 and (lim is None or y<=lim) and (after is None or y>=after)
    w=words(o['name']); house=o['type'] in HOUSE_T and not NOT_HOUSE.search(o['name'])
    pick=None; why=[]; flags=[]
    # 1) the center's own record, same distinctive name
    cen,exact=cen_of(o)
    if exact and len({c['year'] for c in exact})==1: cen=exact
    elif cen and samename[(frozenset(w),o['city'])]>1: flags.append('two listings share the name'); cen=[]
    ys=sorted({c['year'] for c in cen})
    if len(ys)>1: flags.append(f'center records disagree {ys}')
    elif ys:
        if ok_y(ys[0]): pick=dict(kind='center',**cen[0])
        else: flags.append(f"center record {ys[0]} {'is 2026 (unknown)' if ys[0]==2026 else 'after: '+limwhy}")
    # 2) the director's own couple record at the listing's town
    cps=[c for c in o['cpl'] if c['town'] or c['km']<2]
    good=[]
    for c in cps:
        hq=[x for x in c['other'] if FED.search(x[1] or '') and x[7] is not None and x[7]<40]
        oth=[x for x in c['other'] if not FED.search(x[1] or '')]
        used=[x for x in oth if x[6]]
        # rival listings the record could be dating: same town when the record names the town, else within 40 km
        near=[x for x in oth if (x[2] or '')==o['city'] or (x[7] is not None and x[7]<(15 if c['town'] else 40))]
        yr=lambda x: x[3] if x[3] else cenpick.get(x[0])
        # a rival: another house of theirs nearby, undated or dated within 3 years of the record (it may be that one's)
        rival=[x for x in near if not NOT_HOUSE.search(x[1] or '') and (yr(x) is None or abs(yr(x)-c['year'])<=3)]
        mains=[x for x in near if x not in rival and not NOT_HOUSE.search(x[1] or '')]
        sametown=rival
        if used: flags.append(f"couple {c['year']} already dates {used[0][1]}"); continue
        if not ok_y(c['year']): flags.append(f"couple {c['year']} {'is 2026' if c['year']==2026 else 'after: '+limwhy}"); continue
        # the Dec 7 rule: a couple year 5+ years before a 2005+ listing year is more likely their arrival than this house
        if o['conf'] in ('low-listing','fallback') and lim and lim>=2005 and lim-c['year']>=5: flags.append(f"couple {c['year']} is {lim-c['year']} years before its listing ({lim}): kept the listing year"); continue
        good.append(dict(c, sametown=sametown, mains=[(x[1],yr(x)) for x in mains+hq]))
    if not pick and good:
        if not house: flags.append(f"couple {good[0]['year']} but not a house ({o['type']})")
        else:
            yy=sorted({c['year'] for c in good})
            if len(yy)>1: flags.append(f'couple records disagree {yy}')
            else:
                c=good[0]
                if c['sametown']:
                    flags.append('couple also leads, nearby: '+'; '.join(f"{x[1]} ({x[3]} {x[4]})" for x in c['sametown']))
                else: pick=dict(kind='couple',**c)
    elif pick and good and good[0]['year']!=pick['year']: flags.append(f"couple record says {good[0]['year']}")
    res.append(dict(id=o['id'],name=o['name'],city=o['city'],country=o['country'],shetach=o['shetach'],type=o['type'],conf=o['conf'],year=o['year'],listed=o.get('listed'),
                    lim=lim,limwhy=limwhy,pick=pick,flags=flags,decision='use' if pick else 'skip'))
json.dump(res,open(D+'/decide.json','w'),ensure_ascii=False,indent=0)
cnt=collections.Counter((r['country'] if r['country'] in ('US','CA','FRA','RUS','UKR','ARG','BRA','GBR','AUS') else 'other', r['decision'],(r['pick'] or {}).get('kind')) for r in res)
for k,v in sorted(cnt.items()): print(k,v)
print('use',sum(1 for r in res if r['decision']=='use'),'of',len(res))
