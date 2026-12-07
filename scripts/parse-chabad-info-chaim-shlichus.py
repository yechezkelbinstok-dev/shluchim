# Parse Chabad Info's weekly interview column "חיים שליחות" (Shishi Info magazine, Sept 2022 - Jan 2025, one shliach a
# week, free-form questions) from copies saved in .cache/chabad-info-chaim-shlichus/<chabad.info id>.html
#   ->  data/sources/chabad-info-chaim-shlichus.json
# Keeps for each article: url, date, title, the interviewee line, and the sentences that say when they started.
# The full text stays in .cache only. MATCH records, by hand, which listing each article was used for (Dec 7, 2026).
import re, html, glob, json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = R + '/.cache/chabad-info-chaim-shlichus'
MATCH = {  # article id: (listing id, what was done in data/founding-years.json)
 '905042': ('118326', 'Kiryat Hayovel: 2000 -> 1998 (5758, HIGH)'),
 '970953': ('118145', 'Kiryat Ono: 2003 -> 1982 (his parents founded it in 5742, HIGH)'),
 '951667': ('559417', 'JRCC @ Rockford: 1987 -> 1988 (the JRCC\'s first Chabad house, 5748, HIGH)'),
 '855139': ('5351378', 'Neot Peres: 2022 -> 2019 (MEDIUM)'),
 '1097669': ('118256', 'Shlomi: new, 1991 (Chanukah 5752, after a shliach of about a year; MEDIUM)'),
 '892994': ('extra-philippines-el-nido', 'El Nido: new, 2022 (two weeks before Pesach 5782, HIGH)'),
 '885047': ('extra-guatemala-san-pedro', 'San Pedro La Laguna: new, 2012 (came in 5772 before Pesach; MEDIUM)'),
 '833045': ('extra-us-springfield-il-turen', 'Springfield IL: new, 2013 (first came Elul 5773 as a bochur; MEDIUM)'),
 '919772': ('118058', 'Hod Hasharon: 1991 confirmed ("32 years" in Nissan 5783); MEDIUM, a previous shliach is mentioned'),
 '990564': ('118085', 'Old City Jerusalem: 1991 confirmed (5751), raised to HIGH'),
 '996129': ('4175189', 'Telem: 2015 confirmed, raised to HIGH'),
 '863841': ('6523329', 'Cozumel: 2009 confirmed; Hebrew year 5770 -> 5769 (three months in, swine flu, spring 2009)'),
 '1095326': ('118167', 'Sderot: 1987 agrees ("close to forty years"); note'),
 '1102422': ('118565', 'Moron: 2001 agrees (first Torah two years in, 5763); note'),
 '1093244': ('6106357', 'Kever David: note only (a decade of activity, a fixed place only in 5784); year left 2023'),
 '869510': ('118148', 'Kiryat Gat: note only (the Butbuls there since 5746; the house\'s own start not said)'),
 '1104504': ('6651789', 'Nairobi: note; lowered to LOW (his brother founded the Chabad house over a decade earlier)'),
}
OTHER = {  # checked, nothing entered
 '966701': 'Zanzibar: the Neemans came for Tishrei 5783 (Sept 2022); Rabbi Shneur Shmulevitz opened the first Chabad house there some years earlier (year not given)',
 '980606': 'La Paz: the Kupchiks came about 2016 ("7 years") to a house already running; its start not given',
 '853898': 'Weligama: came shortly before Yom Kippur; the year is not given',
 '888936': 'Manali: a Chabad house there by 5778 (Rabbi Chezi Naparstek); no founding year',
 '957776': 'Sri Lanka (Roni Arad): started about 2015-16, two seasonal houses; not one of our listings',
 '865903': 'Playa del Carmen (Chaim Brod): rented the first place about 2009 ("13 years ago" in 2022); not one of our listings',
 '902757': 'Tefen (Kuti Miodovnik): "19 years" in 2023; not one of our listings',
 '915024': 'Safed sports grounds (Gershon Fried): 5753; not one of our listings',
 '955319': 'Holon (Michael Gutzel): "7 years" in 2023; not one of our listings',
 '1175668': 'Gonesse, France (David Haviv): in France from 12 Tammuz 5767; not one of our listings',
 '1137868': 'Two first-year shluchim (Mendy Hillel, Kfar Saba; Mendy Mizrachi, Zanoach), out in 5784; not in our listings',
}
START = re.compile(r'תש[א-ת]?["״][א-ת]|ה\'?תש|(?<!\d)(?:19|20)\d\d(?!\d)|לפני (?:כ-?)?\S+ שנ|מזה \S+ שנ|כבר \S+ שנ|\S+ שנים של שליחות|עשור')
VERB = re.compile(r'יצאנו|יצאתי|הגענו|הגעתי|התחלנו|התחלתי|הקמנו|הקימו|פתחנו|פתח |התחילה השליחות|בשליחות|שליחות')
def text(h):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', h, flags=re.S)
    t = re.sub(r'<br\s*/?>', '\n', t); t = re.sub(r'</(p|div|li|h\d)>', '\n', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    t = re.sub(r'[ \t\r\xa0]+', ' ', t); return re.sub(r'\n\s*\n+', '\n', t).strip()
def meta(h, p):
    m = re.search(r'<meta property="' + p + r'" content="([^"]*)"', h); return html.unescape(m.group(1)) if m else None
out = []
for p in sorted(glob.glob(SRC + '/*.html'), key=lambda x: int(os.path.basename(x)[:-5])):
    k = os.path.basename(p)[:-5]; h = open(p, encoding='utf-8').read()
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', h)
    i = h.find('chb-article__body'); body = h[i:] if i >= 0 else h
    j = min([x for x in (body.find('chb-article__foot'), body.find('</article>')) if x > 0] or [len(body)])
    t = text(h[h.find('chb-article__lead'):i] if i > 0 else '') + '\n' + text('<' + body[:j])
    m = (re.search(r'השבוע ראיינו את (.{5,200}?)(?:[.:]|\n| על )', t) or re.search(r'(השליח (?:הרב )?[^\n,.:•\'"]{3,60})', meta(h, 'og:title') or '')
         or re.search(r'(?:ראיינו את|עם) (השליח (?:הרב )?[^\n,.:]{3,60})', t))
    sents = [s.strip() for s in re.split(r'(?<=[.?!])\s+|\n', t) if START.search(s) and VERB.search(s) and 12 < len(s) < 400]
    e = dict(id=k, url=canon.group(1) if canon else f'https://chabad.info/shishi-info-magazine/{k}/',
             date=(meta(h, 'article:published_time') or '')[:10], title=meta(h, 'og:title'),
             interviewee=m.group(1).strip() if m else None, start_lines=sents[:6])
    if k in MATCH: e['listing'], e['used'] = MATCH[k]
    elif k in OTHER: e['checked'] = OTHER[k]
    else: e['checked'] = 'no start year for a house we list'
    out.append(e)
about = ("Chabad Info (chabad.info), Shishi Info magazine, weekly column 'חיים שליחות' (Sept 2022 - Jan 2025): one shliach "
         "a week on how he came to his place and the early days. Free-form, so only some say when they started. Pages "
         "fetched through Firecrawl (the site refuses plain requests); full text kept in .cache only.")
json.dump(dict(about=about, items=out), open(R + '/data/sources/chabad-info-chaim-shlichus.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'articles;', sum(1 for e in out if e.get('start_lines')), 'with a start line;', sum(1 for e in out if 'listing' in e), 'used')
