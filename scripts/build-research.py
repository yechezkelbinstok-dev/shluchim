#!/usr/bin/env python3
"""Builds web/data/research.json and web/data/research-notes.json, the data of web/research.html: the founding-years
research at a glance (owner, Dec 8: "some sort of visualization to see, what's researched, what's not, what has a date
... What the source is, viewing the sources").

Every listing of the main map (web/data/centers.geojson) but the mushrooms and the kicked-off, joined with its entry in
data/founding-years.json. Its status is the entry's confidence (high, medium, low, range, by2004, open, fallback, batch) or 'none' (no
entry yet). Left out of the counts, as in work/founding-years/progress.py, but still shown: mikvahs ('mikvah') and the
Crown Heights listings the owner chose not to research ('skip'). Each source link gets its site (chabad.org's own
center pages are 'chabad.org listing') and a kind of site (FAMILIES), for the page's "By source" statistics, and each note
the part of it to show beside its source ('q': the sentence that names the source, with its quotation). The notes go in
their own file, read only when a listing or the list is opened. Rerun after any change to data/founding-years.json:  python3 -I scripts/build-research.py
"""
import json, os, re, datetime
from urllib.parse import urlparse

ROOT = os.getcwd()
CENTERS = os.path.join(ROOT, 'web/data/centers.geojson')
SHETACHIM = os.path.join(ROOT, 'web/data/shetachim.json')
YEARS = os.path.join(ROOT, 'data/founding-years.json')
OUT = os.path.join(ROOT, 'web/data/research.json')
NOTES = os.path.join(ROOT, 'web/data/research-notes.json')


# ---- where each year comes from (owner, Dec 8: 'how many are sourced from here, how many are sourced from there, and then
# you can actually go look at the source and see the sentence or the website'): each source link's site, the kind of site,
# and the sentence of the note that quotes it

FAMILIES = [  # [key, label, what it is]
    ["tri", "therebbesimpact.com", "Its center and shliach records"],  # its own category (owner, Dec 8)
    ['listing', "chabad.org listing dates", "The listing's own chabad.org page or its publishing date"],
    ['chabadnews', "Chabad news sites", "CrownHeights.info, COLlive, Lubavitch.com, chabad.org news, Anash, Shturem, Beis Moshiach..."],
    ['press', "Jewish and general press", "Community papers, JTA, local and national newspapers"],
    ['own', "Centers' own sites", "A Chabad center's or school's own website (its own or a related center's)"],
    ['register', "Registers and filings", "State and national company, charity, school and IRS records"],
    ['archive', "Archives and libraries", "Web archive copies, digitized papers and collections, the Rebbe's letters, JCR-UK"],
    ['wiki', "Encyclopedias", "Wikipedia, Chabadpedia"],
    ['social', "Social media and profiles", "Facebook, Instagram, LinkedIn, X, Yelp"],
    ['fund', "Fundraising pages", "Charidy, GoFundMe, Donorbox..."],
    ['other', "Other sites", "Everything else"],
    ['none', "No source link", "Not researched yet, or researched with nothing found"],
]
F = {
    'tri': {'therebbesimpact.com'},
    'chabadnews': {'crownheights.info', 'collive.com', 'lubavitch.com', 'chabad.org', 'anash.org', 'chabadinfo.com', 'chabad.info',
        'col.org.il', 'beismoshiach.org', 'derher.org', 'chabadnews.us', 'vinnews.com', 'jabad.tv', 'lchaimweekly.org', 'shluchim.org',
        'chabadlive.com', 'feor.ru', 'fjc-fsu.org', 'chinuchoffice.org', 'tzivoshashem.org', 'myjli.com', 'torahcafe.com', 'ncfje.org',
        'jabad.org.ar', 'chabad.org.il', 'judaismlive.com', 'kosherdelight.com', 'chabadworld.net', 'shturem.net'},
    'press': {'thejc.com', 'jweekly.com', 'jewishaz.com', 'clevelandjewishnews.com', 'jta.org', 'jewishjournal.com', 'jewishchronicle.org', 'jewishlink.news',
        'jewishindependent.ca', 'jewishexponent.com', 'washingtonjewishweek.com', 'kcjc.com', 'stljewishlight.org', 'tcjewfolk.com',
        'jewishledger.com', 'queensjewishlink.com', 'heritagefl.com', 'thecjn.ca', 'thechai.com', 'jns.org', 'jewishlouisville.org',
        'sdjewishworld.com', 'ijn.com', 'jewishstandard.timesofisrael.com', 'blogs.timesofisrael.com', 'itongadol.com', 'periodismokosher.com.ar',
        'patch.com', 'sandiegouniontribune.com', 'ocregister.com', 'capenews.net', 'eastbaytimes.com', 'gotowncrier.com', 'latimes.com',
        'nytimes.com', 'jewishpress.com', 'algemeiner.com', 'amimagazine.org', 'jewishtelegraph.com', 'jewishnewsva.org', 'jewishtimes.com',
        'jewishjournal.org', 'jewishobservernashville.org', 'jewishchronicle.timesofisrael.com', 'jewishrhody.com', 'jewishboston.com',
        'albertajewishnews.com', 'atlantajewishtimes.com', 'azjewishpost.com', 'ottawajewishbulletin.com', 'thejewishnews.com',
        'jewishstandard.com', 'njjewishndev.timesofisrael.com', 'daytonjewishobserver.org', 'jewishuniversal.com', 'jewishportland.org',
        'cincyjewfolk.com', 'jewishwebsite.com', 'orjewishlife.com', 'sacjewishlife.org', 'shalomaustin.org', 'shalomseattle.org',
        'shalomraleigh.org', 'yourobserver.com', 'sjlmag.com', 'radiojai.com', 'bocaratonobserver.com', 'thecoastalstar.com',
        'happeningsmagazinepa.com', 'umdmitzpeh.com', 'qns.com', 'bklyner.com', 'brooklyneagle.com', 'towntopics.com', 'tuscaloosanews.com',
        'tricountysentry.com', 'southfloridasuntimes.com', 'smmirror.com', 'cvindependent.com', 'toledoblade.com', 'sltrib.com',
        'thedp.com', 'tapinto.net', 'voyagemia.com', 'dailybreeze.com', 'kesq.com', 'simivalleyacorn.com', 'wtxl.com',
        'bocaratontribune.com', 'santacruzsentinel.com', 'thejustice.org', 'wrnjradio.com', 'spartaindependent.com', 'tuftsdaily.com',
        'recordnet.com', 'columbian.com', 'thedartmouth.com', 'montereycountynow.com', 'chicagotribune.com', 'newhavenindependent.org',
        'mi-reporter.com', 'qctimes.com', 'montrealgazette.com', 'chicoer.com', 'mountpleasantmagazine.com', 'spokesman.com',
        'lakerlutznews.com', 'mpacorn.com', 'thebrownandwhite.com', 'parklandtalk.com', 'rrstar.com', 'dailyherald.com',
        'blog.thesuburban.com', 'baltimoresun.com', 'danvillesanramon.com', 'observerlocalnews.com', 'elonnewsnetwork.com',
        'capitolhillseattle.com', 'shorelineareanews.com', 'wmar2news.com', 'marinij.com', 'championnewspapers.com', 'pinalcentral.com',
        'almanacnews.com', 'outlooknewspapers.com', 'vineyardgazette.com', 'mv-voice.com', 'ksl.com', 'waterburyroundabout.org',
        'postbulletin.com', 'tpr.org', 'nevadaappeal.com', 'margatetalk.com', 'desertsun.com', 'eagletribune.com', 'boston.com',
        'oakparktalon.org', 'pasadenamag.com', 'sierrasun.com', 'connectionnewspapers.com', 'archive.centraljersey.com', 'oxfordobserver.org',
        'news.tulane.edu', 'today.usc.edu', 'thevailvoice.com', 'jewishmiami.info', 'spotlightdelaware.org', 'panamaprattle.blogspot.com',
        'jewishbc.ca', 'jewishtoronto.com', 'juf.org', 'myjewishdetroit.org', 'jewishnh.org', 'lchaimtolife.com',
        'dallasdoinggood.com', 'whenandwhereinboston.org', 'jewishsightseeing.com', 'totallyjewishtravel.com', 'koshertravelinfo.com',
        'yeahthatskosher.com', 'jewishcommerce.org', 'jewishtrivalley.com', 'jewishriceu.com'},
    'register': {'data.ny.gov', 'projects.propublica.org', 'search.sunbiz.org', 'data.pa.gov', 'data.ct.gov', 'donneesquebec.ca',
        'ised-isde.canada.ca', 'open.canada.ca', 'data.gov.il', 'data.colorado.gov', 'data.oregon.gov',
        'find-and-update.company-information.service.gov.uk', 'register-of-charities.charitycommission.gov.uk', 'ccld.dss.ca.gov',
        'bizprofile.net', 'govinfo.gov', 'cdn2.buenosaires.gob.ar', 'vaadhakehilot.amia.org.ar', 'veyadata.org', 'privateschoolreview.com',
        'chaplain.house.gov', 'americantowns.com', 'causes.benevity.org', 'idealist.org', 'get-information-schools.service.gov.uk',
        'teacherstrading.com', 'mikvah.org', 'mikveh.blogspot.com', 'waymarking.com', 'chainetwork.com', 'nybetdin.org'},
    'archive': {'web.archive.org', 'archive.org', 'digital.bentley.umich.edu', 'cdnc.ucr.edu', 'nli.org.il', 'special.library.unlv.edu',
        'exploreuk.uky.edu', 'jewishgen.org', 'issuu.com', 'scalar.usc.edu', 'chabadlibrary.org', 'jwa.org', 'jewishbuffalohistory.org',
        'sandiegohistory.org', 'culteducation.com', 'historic-treasures.sites.tab.bot', 'archivo.jabad.org.ar', 'scholarworks.waldenu.edu',
        'cst.tau.ac.il', 'rca.edu', 'lawschool.cornell.edu', 'psu.edu', 'udel.edu', 'unr.edu', 'interfaith.wisc.edu', 'metacast.app'},
    'wiki': {'en.wikipedia.org', 'he.wikipedia.org', 'chabadpedia.co.il', 'chabadpedia.com', 'chtzizutybm.miraheze.org'},
    'social': {'facebook.com', 'instagram.com', 'linkedin.com', 'x.com', 'yelp.com', 'm.yelp.com', 'limmudseattle2019.sched.com'},
    'other': {'firstliberty.org', 'kmrtours.com', 'tribester.com', 'mikecohen.ca', 'oldcitydistrict.org'},
    'fund': {'charidy.com', 'gofundme.com', 'donorbox.org', 'givemiamiday.org', 'ultracamp.com'},
}
FAM_OF = {h: k for k, hs in F.items() for h in hs}
OWN = re.compile(r'chabad|jabad|habad|lubavitch|loubavitch|jewish|yjp|shul|yeshiva|cheder|chai|torah|mikva|mikve|beis|bais|beth|kosher|'
                 r'menachem|gani|rivkah|jrcc|jcc|centrepointe|chaya|shalom|maayan|mesivta|kehilla|lchaim|friendship|ochabad|zabsplace|'
                 r'ourkindnesskitchen|kindness|cgialbany|ascentofsafed|betyossef|jgradspgh|tikvah|mazel|jlife|gotchabad|cpycenter|wellsprings|fcvegas|fcla|fcpgh|fwjf|jhssa|dtalv|'
                 r'baischabad|thepsjews|jew|pittsford|oxfordchabad|nottschabad|mmscdayschool|centroleoded|lecfl|onetorahway|beitchana|'
                 r'friendsofrefugees|firstliberty|unitedjewishgenerations|theuptownchabad|cuchabad|qchabad|westchabad|spchabad|menlochabad|'
                 r'balachabad|sbchabad|bethelcongregation|shaareyzedek|teichmanmikvah|mylittleschool|bethrivkah|pasadenajewishacademy|'
                 r'cambridgepreschool|baismenachem|yichabad|sharonfriends|chedermenachem|orchayalive|6916116edb4cc|chabadatpitt|squarespace|weebly|'
                 r'beehiiv|sites\.google|bcfriendship|themtc|kmrtours|tribester|jewcsc|thefamilychabad|chabadcares|lubavitchgani|mychaicenter')


def site_of(url):
    """(site key, family) of a source URL. chabad.org's center pages and their API records are the listing itself."""
    if not url:
        return '', 'none'
    u = urlparse(url)
    h = (u.hostname or '').lower()
    h = re.sub(r'^(www\d?|w2|m)\.(?=[^.]+\.[^.]+)', '', h)
    if h == 'chabad.org' and re.match(r'/(jewish-centers/|api/v2/chabadorg/centers/|api/content/\d+/metadata)', u.path or ''):
        return 'chabad.org listing', 'listing'
    fam = FAM_OF.get(h)
    if not fam:
        fam = 'own' if OWN.search(h) else 'other'
    return h, fam


# a quotation in a note: '...' (or "..." / “...”), opened after a space or bracket and closed before a space or punctuation,
# so the apostrophes of "Merkos L'Inyonei" or "isn't" are not taken for one
QUOTE = re.compile(r"""(?:(?<=^)|(?<=[\s(\[:—–]))(['"“])(?=\S)(.+?)(?<=\S)(['"”])(?=$|[\s.,;:)\]!?…—–-])""", re.S)
ABBR = re.compile(r'(?:\b(?:INC|LLC|LTD|CORP|CO|St|Rd|Ave|Dr|Mr|Mrs|Ms|Jr|Sr|Inc|Ltd|Co|vol|No|no|p|pp|Mt|Ft|Blvd|approx|ca|cf|e\.g|i\.e|U\.S|U\.K|Bros|Corp|Dept|Univ|Hwy|Pkwy|Ste|Apt|Rev|Prof|R)|\b[A-Z])$')
BOILER = re.compile(r"^(No founding year found yet|Its chabad\.org listing|Director:|Before:|Was \w+ conf|Earlier note|Fallback|Lead:)")
TRI_BOILER = re.compile(r"\(the site names Merkos[^()]*\):\s*")
OWNER_NEAR = re.compile(r"owner[^.']{0,40}$", re.I)


def spans(note):
    out = []
    for m in QUOTE.finditer(note):
        o, c = m.group(1), m.group(3)
        if (o == "'" and c != "'") or (o in '"“' and c not in '"”'):
            continue
        out.append((m.start(), m.end()))
    return out


def sentences(note, qs):
    """[start, end) of each sentence: a full stop, then a space and a capital, outside a quotation and after no abbreviation"""
    inq = lambda i: any(a < i < b - 1 for a, b in qs)
    cuts, start = [], 0
    for m in re.finditer(r'[.!?](?=\s+[A-Z(\'"“\d])', note):
        i = m.start()
        if inq(i) or ABBR.search(note[max(0, i - 12):i]):
            continue
        cuts.append((start, i + 1))
        start = m.end()
        while start < len(note) and note[start].isspace():
            start += 1
    if start < len(note):
        cuts.append((start, len(note)))
    return cuts


ALIAS = {
    'projects.propublica.org': ['IRS', 'ProPublica'], 'search.sunbiz.org': ['Sunbiz', "Florida's registry"],
    'data.ny.gov': ['Department of State'], 'data.pa.gov': ['Department of State'], 'data.ct.gov': ['Secretary of the State'],
    'chabad.org listing': ['listing went up', 'listing (published', 'listing was published', 'first online directory', 'listing number',
                           'listings published'],
    'web.archive.org': ['archived', 'Wayback'], 'chabadlibrary.org': ['Igros', 'chabadlibrary'], 'en.wikipedia.org': ['Wikipedia'],
    'he.wikipedia.org': ['Wikipedia', 'ויקיפדיה'], 'chabadpedia.co.il': ['Chabadpedia', 'חב"דפדיה'], 'jewishgen.org': ['JCR-UK'],
    'data.gov.il': ['Education Ministry'], 'donneesquebec.ca': ['Québec', 'Quebec'], 'chinuchoffice.org': ['Chinuch Office'],
    'therebbesimpact.com': ['therebbesimpact'], 'crownheights.info': ['CrownHeights.info', 'CHInfo'], 'collive.com': ['COLlive'],
    'anash.org': ['Anash'], 'beismoshiach.org': ['Beis Moshiach'], 'col.org.il': ['COL ', 'חב"ד און ליין'],
    'ised-isde.canada.ca': ['Corporations Canada'], 'open.canada.ca': ['Canada Revenue', 'CRA', 'charity'],
    'find-and-update.company-information.service.gov.uk': ['Companies House'],
    'register-of-charities.charitycommission.gov.uk': ['Charity Commission'],
}
GENERIC = {'chabad', 'jewish', 'lubavitch', 'data', 'search', 'projects', 'digital', 'archive', 'web', 'www', 'blogspot', 'google',
           'sites', 'timesofisrael', 'facebook', 'instagram'}
REMARK = re.compile(r"^(LOW|MEDIUM|HIGH|RANGE|OPEN) \(|^(Medium|Low|High) until|^(Medium|Low|High)[:.]")


def excerpt(note, url='', site='', cap=420):
    """(start, end) of the part of a note to show beside its source: the sentence that names the source (its link, its site,
    or what the site is called in the notes), with a quotation if it has one; else the first sentence with a quotation (not
    the owner's words), or the first that says something. therebbesimpact.com's boilerplate is skipped."""
    if not note:
        return None
    qs = spans(note)
    sents = sentences(note, qs)
    if not sents:
        return None
    cut = min([i for i in (note.find(' Before: '), note.find('Earlier note:')) if i > 0] or [len(note)])
    good = [q for q in qs if not OWNER_NEAR.search(note[max(0, q[0] - 60):q[0]]) and not TRI_BOILER.search(note[max(0, q[0] - 300):q[0] + 1])]
    names = [n.lower() for n in ALIAS.get(site, [])]
    if url:
        names.append(url.lower())
    if site and site != 'chabad.org listing':
        names.append(site.lower())
        lab = site.split('.')[-2] if '.' in site else site
        if len(lab) >= 5 and lab not in GENERIC:
            names.append(lab.lower())
    best, pick = None, None
    for s in sents:
        if s[0] >= cut:
            break
        t = note[s[0]:s[1]]
        tl = t.lower()
        sq = [q for q in good if s[0] <= q[0] < s[1]]
        named = any(n in tl for n in names)
        score = (3 if named else 0) + (1 if sq else 0) - (2 if not named and (REMARK.match(t) or BOILER.match(t)) else 0)
        if best is None or score > best[0]:
            best, pick = (score, s), (sq[0] if sq else None)
    a, b = best[1]
    m = TRI_BOILER.search(note, a, b)
    if m:
        a = m.end()
    if b - a > cap:
        if pick and pick[0] - a > cap // 3:
            a = max(a, pick[0] - cap // 3)
            a = note.find(' ', a) + 1 or a
        if b - a > cap:
            r = note.rfind(' ', a, a + cap)
            b = r if r > a else a + cap
    return a, b


def u16(s, i):
    return len(s[:i].encode('utf-16-le')) // 2


def is_mikvah(c):
    return (c.get('type') or '').lower().startswith('mik') or 'mikv' in (c.get('name') or '').lower()


def director(c):
    ppl = [p for p in c.get('personnel') or [] if not p.get('isDeceased')]
    ppl.sort(key=lambda p: (not p.get('isDirector'), (p.get('title') or '') != 'Rabbi'))
    p = ppl[0] if ppl else None
    return f"{p.get('title') or ''} {p.get('firstName') or ''} {p.get('lastName') or ''}".strip() if p else ''


def history_by_listing():
    # data/history-records.json: the earlier history at a place, each record on its own (start, end, who sent whom from
    # where); shown on the listing it names in 'listings'
    hp = os.path.join(ROOT, 'data/history-records.json')
    if not os.path.exists(hp):
        return {}
    out = {}
    for r in json.load(open(hp, encoding='utf-8'))['records']:
        c = {k: r[k] for k in ('title', 'from', 'end', 'sentBy', 'via') if r.get(k)}
        if r.get('who'):
            c['who'] = r['who']
        if r.get('sentFrom'):
            c['sentFrom'] = r['sentFrom'].get('name') or r['sentFrom'].get('name_he')
        c['place'] = (r.get('place') or {}).get('name') or (r.get('place') or {}).get('name_he') or ''
        if r.get('endIsPlaceholder') or r.get('fromIsPlaceholder') or not r.get('end'):
            c['revisit'] = True
        for k in ('endHow', 'endEstimate', 'endEstimateHow', 'quote', 'ourNote', 'sources'):
            if r.get(k):
                c[k] = r[k]
        for lid in r.get('listings') or []:
            out.setdefault(lid, []).append(c)
    for v in out.values():
        v.sort(key=lambda c: str(c.get('from') or '9999'))
    return out


HIST = history_by_listing()


def main():
    g = json.load(open(CENTERS, encoding='utf-8'))
    fy = json.load(open(YEARS, encoding='utf-8'))['centers']
    sh = {s['id']: s for s in json.load(open(SHETACHIM, encoding='utf-8'))['shetachim']}
    rows, notes, seen, sites = [], {}, set(), {}
    for f in g['features']:
        p = f['properties']
        lon, lat = f['geometry']['coordinates']
        piece_sid = (p.get('piece') or ':').split(':')[-1]
        for c in p.get('centers') or []:
            if c.get('mushroom') or c.get('formerly'):
                continue
            i = str(c['id'])
            if i in seen:
                continue
            seen.add(i)
            e = fy.get(i) or {}
            sid = e.get('shetach') or piece_sid or ''
            kind = 'mikvah' if is_mikvah(c) else ('skip' if sid == 'crown-heights' and not e else '')
            status = e.get('confidence') or 'none'
            # [id, name, city, shetach, country, lat, lon, year, hebrewYear, date, status, how, source, by, after,
            #  director, kind, type, site (an index into 'sites', -1 for none)]
            site, fam = site_of(e.get('source') or '')
            si = sites.setdefault(site, (len(sites), fam))[0] if site else -1
            rows.append([i, c.get('name') or '', c.get('city') or '', sid, p.get('country') or '', round(lat, 4),
                         round(lon, 4), e.get('year'), e.get('hebrewYear'), e.get('date') or e.get('season') or '',
                         status, e.get('how') or '', e.get('source') or '', e.get('by'), e.get('after'), director(c),
                         kind, c.get('type') or '', si])
            if e:
                n = {'note': e.get('note') or ''}
                ex = excerpt(n['note'], e.get('source') or '', site)
                if ex:  # the sentence to show beside the source, as [start, end) in the page's (UTF-16) string positions
                    n['q'] = [u16(n['note'], ex[0]), u16(n['note'], ex[1])]
                for k in ('earlier', 'lead', 'listed', 'hebrewDate', 'people'):
                    if e.get(k):
                        n[k] = e[k]
                if HIST.get(i):
                    n['history'] = HIST[i]
                notes[i] = n
    shetachim = {k: {'name': s.get('name'), 'head': s.get('headShliach') or ''} for k, s in sh.items()}
    out = {'generated': datetime.date.today().isoformat(), 'shetachim': shetachim, 'families': FAMILIES,
           'sites': [[k, f] for k, (i, f) in sorted(sites.items(), key=lambda x: x[1][0])], 'rows': rows}
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(notes, open(NOTES, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f"{len(rows)} listings, {len(notes)} with an entry; {os.path.getsize(OUT) // 1024} KB + notes "
          f"{os.path.getsize(NOTES) // 1024} KB")


if __name__ == '__main__':
    main()
