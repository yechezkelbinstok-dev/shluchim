# When the Moroccan network's schools closed (Dec 11; owner: "I'd like to have proper closing dates ... estimating by
# when the population left is a last resort"). Every end here comes from the Joint's own files on the Lubavitch schools,
# which it funded: its tables of pupils by town (31 Dec 1961, 31 May 1962, 24 Oct 1962, 31 Dec 1962, 1 May 1963), its
# yearly budgets, and Stanley Abramovitch's reports on his visits (1965-1975). A school that is on one dated list and gone
# from the next closed between the two. `endAfter` is the last date it is documented open; `end` is the first date it is
# documented closed (or gone from the lists). A window wider than about two years is flagged (endIsPlaceholder) and says
# so. JDC Archives: Geneva 1955-64, MO.93 "Morocco: Lubavitcher Yeshiva 1961-1964" (G 55-64 / 4 / 45 / 10); New York
# 1965-74, file 293 "Morocco: Education, 1965-1975" and file 306 "Morocco: Lubavitch, 1965-1975". Read through Firecrawl
# (the PDFs carry a text layer); the page numbers below are the archive's own file names.
G = 'https://search.archives.jdc.org/multimedia/Documents/Geneva55-64/G55-64_CR/G55-64_CR_210/G55-64_CR_210_%s.pdf'
NE = 'https://search.archives.jdc.org/multimedia/Documents/NY_AR65-74/NY65-74_CR/NY65-74_CR_025/NY65-74_CR_025_%s.pdf'
NL = 'https://search.archives.jdc.org/multimedia/Documents/NY_AR65-74/NY65-74_CR/NY65-74_CR_026/NY65-74_CR_026_%s.pdf'
DOC = {
    'j57': G % '0076',   # Abramovitch to Jordan, 25 July 1957, memorandum on the Lubavitch program
    'd57': G % '0012',   # Paris Letter 119 to Kirsch, 20 Dec 1957, on the 1958 budget ('villages are being liquidated')
    'l61': G % '0369',   # Abramovitch to Kirsch, 3 Oct 1962, with the table of pupils on 31.12.61, 31.5.62, 24.10.62
    'l63': G % '0344',   # Loskove to Gorodetzki, 23 May 1963, with the table of pupils on 31.12.62 and 1.5.63
    'b64': G % '0318',   # the 1964 budget as approved, Loskove to Gorodetzki, 7 Apr 1964
    'b64p': G % '0329',  # Gorodetzki's proposed 1964 budget, 8 Dec 1963
    'r65': NE % '0720',  # Abramovitch, report on his visit of 15 Feb-2 Mar 1965
    'r65d': NE % '0703',  # Abramovitch, report on his visit of 20-31 Dec 1965 (11 Jan 1966)
    'r67': NE % '0677',  # Abramovitch, report on his visit of 8-12 Oct 1967
    'r68': NE % '0644',  # Abramovitch, report on his visit of 16-22 Oct 1968 (29 Oct 1968)
    'r69m': NE % '0633',  # Abramovitch, report on his visit of 6-20 Mar 1969
    'r69': NE % '0613',  # Abramovitch, report on his visit of 7-17 Oct 1969 (sent with Haber's letter of 26 Dec 1969)
    'r70': NE % '0600',  # Abramovitch, report on his visit of 15-26 Nov 1970 (2 Dec 1970)
    'r72': NE % '0595',  # Abramovitch, report on his visit, sent 3 Mar 1972
    'm68': NL % '0053',  # Loskove to Abramovitch, 20 May 1968, 'Lubavitch Program' (Meknes)
    'h68': NL % '0056',  # Haber to Abramovitch, April 1968, proposals for the Meknes program
}
T61 = "the Joint's table of Lubavitch pupils by town (31 Dec 1961, 31 May 1962, 24 Oct 1962)"
T63 = "the Joint's table of 31 Dec 1962 and 1 May 1963"
GONE65 = ("Abramovitch's report on his visit of 20-31 Dec 1965: 'In the past the OH and the Lubavitch had many schools in "
          "villages ... The villages have disappeared.'")
CASA69 = ("Abramovitch's report on his visit of 7-17 Oct 1969: 'The Lubavitch schools in the small towns like Erfoud, Midelt, "
          "Kasr-es-Souk were closed because the number of pupils was small and moreover, no teachers could be found to go to "
          "these towns. The Lubavitch program is confined to Casablanca'")
MAR69 = ("in March 1969 the Joint proposed closing 'the Lubavitch schools in the small communities' (Beni Mellal and 'a "
         "dozen other schools in similar communities' were still open)")

# notebook villages on the Dec 1961 table, by the name the table gives them, with its three counts
ON61 = {  # key: (name in the table, 31.12.61, 31.5.62, 24.10.62)
    'taourirt-ouarzazate': ('Taourirt', 12, 0, '-'), 'talmasla': ('Talmasla', 30, 0, '-'),
    'rbat-tinzouline': ("R'Bat", 20, 0, '-'), 'arimimt-zagora': ('Aromynat Zagna', 20, 0, '-'),
    'beni-hayoun': ('Beni Haroum Tagounite', 48, 0, '-'), 'tinghir': ('Tinehrir', 50, '-', '-'),
    'tamnougalt': ('Tamougult', 26, 20, '-'), 'lksaba': ("L'Kensa", 24, 20, '-'), 'imiguern': ("Ouv'sscoud", 33, 33, '-'),
    'ait-boudlal': ('Ait Boudhal', 23, 23, '-'), 'tinjdad': ('Tinejdad', 30, 10, '-'),
    'targa': ('Targa Foulout Elhara', 15, 9, 9), 'lahara': ('Targa Foulout Elhara', 15, 9, 9),
    'imini': ('Emtartscourt Imini', 15, 15, 15), 'ouled-yaakoub-skoura': ('Oulad Yacoub - Kous Maguel', 36, 40, 40),
    'ouled-bouamir': ('Oulad Ben Amir', 39, 39, 39), 'ksaat': ('Guessat', 28, 18, 18), 'ait-zagar': ('Ait Zaguar', 35, 30, 30),
    'tilit-dades': ('Tailit', 64, 50, 50), 'jorf': ('Jorf-Erfoud', 36, 40, 40), 'rissani': ('Rissani', 64, 73, 73),
    'ksar-es-souk': ('Ksar-es-Souk', 140, 145, 145), 'rich': ('Rich', 60, 50, 50), 'outat': ('Outat el Hadj', 60, 50, 50),
    'settat': ('Settat', 75, 50, 50), 'missour': ('Missour', 60, 60, 60), 'erfoud': ('Erfoud', 370, 240, 180),
    'marrakech': ('Marrakech', 140, 145, 145),
}
ON63 = {  # still on the table of 31 Dec 1962 and 1 May 1963: (name there, 31.12.62, 1.5.63)
    'imini': ('Imini', 16, 16), 'ouled-yaakoub-skoura': ('Oulad Maguel', 25, 25), 'ouled-bouamir': ('Oulad Bou Amir', 43, 43),
    'ksaat': ('Guesmat', 18, 18), 'ait-zagar': ('Ait Zaguar', 23, 20), 'tilit-dades': ('Thilit', 50, 55),
    'jorf': ('Jorf', 40, 30), 'rissani': ('Rissani', 70, 50), 'ksar-es-souk': ('Ksar es Souk', 181, 180),
    'rich': ('Rich', 67, 50), 'outat': ('Outat el Hadj', 50, 50), 'settat': ('Settat', 50, 50), 'missour': ('Missour', 60, 50),
    'erfoud': ('Erfoud', 180, 133), 'marrakech': ('Marrakech', 180, 130),
}
# the table's line 'Targa Foulout Elhara' is taken to hold both Targa (תארגא, no. 42 of the 69) and El Hara (לחארא, no. 38)


def _counts61(k):
    n, a, b, c = ON61[k]
    return f"'{n}': {a} pupils on 31 Dec 1961, {b} on 31 May 1962, {c} on 24 Oct 1962 ({T61})"


def _counts63(k):
    n, a, b = ON63[k]
    return f"'{n}': {a} on 31 Dec 1962, {b} on 1 May 1963 ({T63})"


def closings(lastlist):
    """id -> dict(end, endAfter, endHow, flag, src, note). lastlist(key) gives a notebook village's last list (YYYY-MM)."""
    out = {}
    nb = lambda k: 'mor-nb-' + k
    for k in ('taourirt-ouarzazate', 'talmasla', 'rbat-tinzouline', 'arimimt-zagora', 'beni-hayoun', 'tinghir'):
        out[nb(k)] = dict(endAfter='1961-12', end='1962-05', src=['l61'],
                          endHow="closed between 31 Dec 1961 and 31 May 1962: " + _counts61(k))
    for k in ('tamnougalt', 'lksaba', 'imiguern', 'ait-boudlal', 'tinjdad'):
        out[nb(k)] = dict(endAfter='1962-05', end='1962-10', src=['l61'],
                          endHow="closed between 31 May and 24 Oct 1962: " + _counts61(k))
    for k in ('targa', 'lahara'):
        out[nb(k)] = dict(endAfter='1962-10', end='1962-12', src=['l61', 'l63'],
                          endHow="closed between 24 Oct and 31 Dec 1962: " + _counts61(k) + "; not on " + T63 +
                                 " (the line 'Targa Foulout Elhara' is read as Targa and El Hara, nos. 42 and 38 of the 69)")
    for k in ('imini', 'ouled-yaakoub-skoura', 'ouled-bouamir', 'ksaat', 'ait-zagar', 'tilit-dades'):
        out[nb(k)] = dict(endAfter='1963-05', end='1965-12', src=['l61', 'l63', 'r65d'], flag=True,
                          endHow="closed between May 1963 and December 1965: " + _counts61(k) + "; " + _counts63(k) +
                                 "; then " + GONE65 + " Revisit: nothing found yet that names the village between those dates.")
    for k, after, why in (('settat', '1963-05', ''), ('outat', '1963-05', ''), ('jorf', '1963-05', ''), ('rich', '1963-05', ''),
                          ('rissani', '1965-03', "; Abramovitch, Feb-Mar 1965, still counts 'very small children in provincial "
                                                 "communities like Midelt, Erfoud, Risani and elsewhere'"),
                          ('missour', '1964-04', "; 'MISSOUR' is still a line of the 1964 budget (7 Apr 1964)"),
                          ('marrakech', '1964-04', "; 'YESHIVA MARRAKECH' is still a line of the 1964 budget (7 Apr 1964)")):
        out[nb(k)] = dict(endAfter=after, end='1969-10', flag=True, src=['l61', 'l63', 'b64', 'r65', 'r69'],
                          endHow="closed between " + {'1963-05': 'May 1963', '1965-03': 'March 1965', '1964-04': 'April 1964'}[after] +
                                 " and October 1969: " + _counts61(k) + "; " + _counts63(k) + why + "; " + MAR69 + "; " +
                                 CASA69 + ". Revisit: no document found yet that names its own closing.")
    for k in ('erfoud', 'ksar-es-souk'):
        out[nb(k)] = dict(endAfter='1965-03' if k == 'erfoud' else '1963-05', end='1969-10', flag=True, src=['l61', 'l63', 'r65', 'r67', 'r69m', 'r69'],
                          endHow="closed between " + ('March 1965' if k == 'erfoud' else 'May 1963') + " and October 1969 (the last "
                                 "document naming it open, then the first naming it closed; nothing found yet gives its own closing): named "
                                 "among the closed small-town schools: " + CASA69 + ". Before "
                                 "that: " + _counts61(k) + "; " + _counts63(k) + ("; Feb-Mar 1965, 'very small children in "
                                 "provincial communities like Midelt, Erfoud, Risani'" if k == 'erfoud' else '') +
                                 "; Oct 1967, 'Another 300 - 400 children are in small distant villages in the Tefilalet'; " + MAR69 + ".")
    out['mor-midelt'] = dict(endAfter='1965-03', end='1969-10', flag=True, src=['l61', 'l63', 'b64', 'r65', 'r69m', 'r69'],
                             endHow="closed between March 1965 and October 1969 (the last document naming it open, then the first "
                                    "naming it closed; nothing found yet gives its own closing): named among the closed small-town "
                                    "schools: " + CASA69 + ". Before "
                                    "that: 'Midelt' 170 pupils on 31 Dec 1961, 195 on 31 May 1962, 155 on 24 Oct 1962, 155 on 31 "
                                    "Dec 1962, 98 on 1 May 1963; 'TALMUD TORAH MIDELT' in the 1964 budget; Feb-Mar 1965, 'very "
                                    "small children in provincial communities like Midelt, Erfoud, Risani'; " + MAR69 + ".")
    out['mor-beni-mellal'] = dict(endAfter='1969-03', end='1969', src=['l61', 'l63', 'r69m', 'r69', 'r70'],
                                  endHow="closed in 1969, between March and October: Abramovitch visited it in March 1969 ('the "
                                         "small, so-called Yeshiva in Beni-Mellal of 17 boys and Bet-Rivka of 20 girls ... We are "
                                         "closing this school with a heavy heart because funds must be saved'); " + CASA69 +
                                         "; in Nov 1970 he wrote 'A Lubavitch school was closed there two years ago'. Earlier: "
                                         "150 pupils on 31 Dec 1961, 130 in 1962, 140 on 31 Dec 1962, 85 on 1 May 1963.")
    sef = ("closed between May and December 1963: 'Sefrou Beth Rivka' had 100 pupils on 31 Dec 1961, 86 on 31 May 1962, "
           "90 on 24 Oct 1962, 73 on 31 Dec 1962 and 71 on 1 May 1963, with its own lines in the 1963 budget; Gorodetzki's "
           "1964 budget of 8 Dec 1963 and the budget approved on 7 Apr 1964 keep only the Sefrou yeshiva")
    out['mor-sefrou-beisrivkah'] = dict(endAfter='1963-05', end='1963-12', src=['l61', 'l63', 'b64p', 'b64'], endHow=sef)
    out[nb('sefrou')] = dict(endAfter='1963-05', end='1963-12', src=['l61', 'l63', 'b64p', 'b64'],
                             endHow=sef + " (the notebook's Sefrou line begins with the Beis Rivkah's opening, Kislev 5712); "
                                          "the yeshiva, the network's last school in Sefrou, closed from October 1964")
    out['mor-meknes-lipsker'] = dict(endAfter='1968-05', end='1969', src=['h68', 'm68', 'r68'], cpd='מיכאל ליפסקר',
                                     endHow="5729 (1968-69): Chabadpedia, 'הרב מיכאל ליפסקר פעל במקנס משנת תש\"י ועד תשכ\"ט'. "
                                            "The Joint stopped its grants to the Meknes schools in 1968 (the girls' schools "
                                            "after June, the yeshiva and tefillin project at the end of the year; Loskove, 20 May "
                                            "1968: 'Rabbi Lipsker in Meknes is kicking up a storm'), and Abramovitch's report of "
                                            "October 1968 says 'The Meknes schools of the Lubavitch were closed at the end of June 1968'.")
    out['mor-meknes-stam'] = dict(endAfter='1968-05', end='1968-12', src=['h68', 'm68', 'r68', 'r72'],
                                  endHow="the end of 1968 in Meknes: the Joint's 'one time final grant to the Yeshiva and the "
                                         "Tefillin project which will enable them to carry on until the end of the calendar year' "
                                         "(Loskove, 20 May 1968); Abramovitch, October 1968: 'The Meknes schools of the Lubavitch "
                                         "were closed at the end of June 1968'. The tefillin work went on: in 1972 'The Lubavitch "
                                         "continue with their Tefilin project. This is the only source for reliably kosher "
                                         "Tefilin in Morocco' (report sent 3 Mar 1972).")
    # notebook villages that are not on the Dec 1961 table at all
    return out


NOT61 = ("not among the 26 small towns and villages (nor the main towns) on the Joint's table of Lubavitch schools of 31 Dec "
         "1961, so it closed between its last notebook list and the end of 1961; the Joint's 1957-61 budgets give the villages "
         "as one sum ('Villages', 325,000 francs a month in 1957; 'Small villages'), so they do not name it. The Joint's 1957 "
         "files (MO.91) already say the villages were closing: Abramovitch, 25 July 1957, 'In recent years, however, the "
         "Lubavitcher changed the area and method of their work. They began concentrating on larger towns. Emigration has "
         "reduced the number of Jewish communities in small villages'; Paris to Casablanca, 20 Dec 1957, 'with the reports we "
         "are receiving that villages are being liquidated, it is not clear to us how he can be asking for more money for "
         "less villages'. No list of the villages by name was found in the 1957 files either.")


def apply(recs, places_keys, lastlist):
    """Set the ends on the Morocco records in `recs` (list of dicts), in place."""
    by = {r['id']: r for r in recs}
    cl = closings(lastlist)
    for key in places_keys:
        rid = 'mor-nb-' + key
        if rid in cl or key == 'tahasint':
            continue
        cl[rid] = dict(endAfter=lastlist(key), end='1961-12', flag=True, src=['l61', 'j57', 'd57'], endHow='by the end of 1961: ' + NOT61)
    cl['mor-sidi-rahal'] = dict(endAfter='1953-01', end='1961-12', flag=True, src=['l61', 'j57', 'd57'], endHow='by the end of 1961: ' + NOT61)
    for rid, c in cl.items():
        r = by[rid]
        r['end'] = c['end']
        r['endAfter'] = c['endAfter']
        r['endHow'] = c['endHow']
        if c.get('flag'):
            r['endIsPlaceholder'] = True
            r['revisit'] = 'End: a window, not a date (see endHow).'
        else:
            r.pop('endIsPlaceholder', None)
        add = [DOC[s] for s in c['src']]
        if c.get('cpd'):
            import urllib.parse
            add.append('https://chabadpedia.co.il/wiki/' + urllib.parse.quote(c['cpd'].replace(' ', '_')))
        r['sources'] = r.get('sources', []) + [u for u in add if u not in r.get('sources', [])]
    t = by.get('mor-nb-tahasint')
    if t:
        t['ourNote'] = ((t.get('ourNote') + ' ') if t.get('ourNote') else '') + (
            "Not on the Joint's table of 31 Dec 1961 under this name; the table has a school in 'Ouarazate' (19 pupils in "
            "Dec 1961 and May and Oct 1962, 23 on 1 May 1963), which may be this one. When it closed is not known.")
    return cl
