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
G209 = 'https://search.archives.jdc.org/multimedia/Documents/Geneva55-64/G55-64_CR/G55-64_CR_209/G55-64_CR_209_%s.pdf'
EMIG = 'https://moroccanjews.org/home/jewish-emigration-from-morocco/data-on-immigration-to-israel-from-morocco/'
DOC = {
    'v55': G209 % '0935',  # 'LUBAVITCHER VILLAGES': grant and pupils by village, July 1953, Feb 1954, Jan 1955 (MO.89, early 1955)
    'm56': G209 % '0773',  # Gorodetzki's memorandum to Jordan on religious education in North Africa (sent on 3 Sept 1956)
    'v60': G % '0176',   # Laufer (Casablanca) to Abramovitch, 23 June 1960, with 'LUBAVITCH. Détails des villages'
    'emig': EMIG,        # the Jewish Agency's yearly count of Moroccan Jews leaving for Israel (for the video estimates only)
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

# The Joint's sheet 'LUBAVITCHER VILLAGES' (read from the scan): each village's grant in francs a month and its pupils, for
# July 1953, February 1954 and January 1955. Its totals (402,000 fr. and 1,713 pupils; 450,000 and 1,581; 427,500 and 1,568)
# are the whole 'Villages' line of the Lubavitch budget (the Joint's figure for January 1955 is the same 427,500).
V55H = ("the Joint's sheet 'LUBAVITCHER VILLAGES', the grant (francs a month) and pupils of each village in July 1953, "
        "February 1954 and January 1955 (sent from Casablanca early in 1955)")
V55 = {  # key: (name on the sheet, July 1953, February 1954, January 1955); each (francs, pupils), or None if not listed
    'sifa': ('Sifa', (6000, 25), (6000, 20), (6000, 20)),
    'goulmima': ('Goulimine', (9000, 40), (11000, 40), (11000, 30)),
    'kerrando': ('Kerrando', (10000, 60), (10000, 52), (8000, 25)),
    'berguent': ('Berguent', (16000, 50), (13000, 39), ('-', 35)),
    'el-aioun': ('El Ayoun', (22000, 70), (30000, 36), (20000, 30)),
    'taourirt': ('Taourirt', (20000, 90), (28000, 71), (31000, 75)),
    'taza': ('Taza', (12000, 40), (10000, 25), (10000, 25)),
    'tadla': ('Kasba Tadla', (5000, 50), (5000, 55), (10000, 50)),
    'sidi-rahal': ('Sidi Rahal', (12000, 94), (15000, 70), (15000, 60)),
    'tanant': ('Tanaut', (7000, 22), (7000, 18), (7000, 12)),
    'briza': ('Brize', (6000, 18), (6000, 18), (6000, 16)),
    'tizgin': ('Tizguin', (6000, 30), (10000, 28), (9000, 20)),
    'tagmout': ('Tagmout', (6000, 20), (6000, 21), (6000, 20)),
    'ait-rba': ('Ait Rabaa', (5000, 15), (5000, 15), (5000, 16)),
    'agouim': ('Agourim', (4000, 15), (4000, 13), (4000, 17)),
    'aslin': ('Aslin', (4000, 16), (6000, 16), (6000, 23)),
    'tikirt': ('Tikert', (6000, 15), (6000, 20), (6000, 20)),
    'tahasint': ('Tamazent Ouarzazat', (6000, 19), (6000, 16), (6000, 11)),
    'aslim-agdz': ('Aslin Agdz', (3000, 14), (4000, 12), (4000, 15)),
    'timsla': ('Timsla', (3000, 16), (3000, 13), (3000, 13)),
    'mansouria-zagora': ('Mansouria', (4000, 16), (4000, 12), (4000, 10)),
    'astour-zagora': ('Astour', (4000, 12), (4000, 13), None),
    'mhamid': ("L'Mahamid", (4000, 17), (4000, 17), (4000, 17)),
    'ibergouchen': ('Hergoussun (written in by hand: Ybergoussin)', (3000, 19), (3000, 17), None),
    'asfalou-tinghir': ('Asfalou Tinerhir', (3000, 11), (4000, 11), (4000, 13)),
    'imaounin': ('Ymanim Telouet', (3500, 12), (3500, 11), (3500, 15)),
    'igil-lbayan': ('Yguel Sibyan', (4000, 26), (4000, 23), (4000, 20)),
    'younin': ('Younin', (5000, 25), (5000, 22), (5000, 30)),
    'tabougimt': ('Tabought', (4000, 12), (3000, 12), (3000, 13)),
    'igraysh': ('Ygreis', (4500, 19), (5500, 18), (5500, 20)),
    'aklouf': ('Aklouf', None, None, (3000, 13)),
    'tondout': ('Tondout', (3000, 20), None, None),
}
# notebook places on no column of the sheet (and on no later list): gone from the village line by July 1953
NONE55 = ('ksari', 'oued-zem', 'boulemane', 'ait-ouzzine', 'kelaa-mgouna', 'tizgi', 'martimprey',
          'tamza', 'sde-chaim', 'zerktan', 'berfan', 'achkir', 'petitjean', 'tizi-telouet')
# not on the sheet under their own names, but each may be a line that is there under another reading
ALIAS = {'arwaiat-zagora': "'Aroumyat Zagan (Zagora)', read here as ערימימת זאגורא (no. 31 of the 69)",
         'min-dlimibi': "'Imini' (no. 19 of the 69; מין דלימיבי may be 'Mines de l'Imini')"}

# The Joint's list 'LUBAVITCH. Détails des villages', sent from Casablanca on 23 June 1960: 25 places, 926 pupils, 22
# teachers, and the salaries paid for October 1959, November 1959 and April 1960.
V60H = ("the Joint's list 'LUBAVITCH. Détails des villages' sent from Casablanca on 23 June 1960 (25 places, 926 pupils; "
        "teachers' salaries for October and November 1959 and April 1960)")
V60Q = ("its covering letter: 'certains d'entre eux ont cessé momentanément de fonctionner par suite de la défection du "
        "rabbin local'")
V60GAP = ("four villages missing from the 1960 list (Beni Hayoun Tagounite, Ait Boudlal, Tinjdad, Targa) are back on the "
          "table of 31 Dec 1961, so a village off one list could still reopen")
V60NOTEACHER = {'agouim': ('Agouim', 23), 'tikirt': ('Tsikert', 20), 'mhamid': ("L'Mohamed", 11)}
M56 = ("Gorodetzki to the Joint after his visit of July 1956: 'A number of people having left for Israel, the small villages "
       "have become empty and the small number of families that have remained do not find it possible anymore to go on "
       "living in the villages and have therefore moved to town'")
LATE57 = ("Abramovitch, 25 July 1957: 'Emigration has reduced the number of Jewish communities in small villages'; Paris to "
          "Casablanca, 20 Dec 1957: 'villages are being liquidated'")

# Estimates for the video only (endEstimate): never a documented date, kept apart from end/endAfter, given only where the
# end is still a window wider than about two years.
EST56 = ("Its window is January 1955 to October 1959; the Jewish Agency "
         "counts 24,994 Moroccan Jews leaving for Israel in 1955, 36,301 in 1956, 8,578 in 1957, 1,803 in 1958 and 3,325 in "
         "1959, so half of the window's emigrants had left by the middle of 1956, and in the summer of 1956 Gorodetzki wrote "
         "that 'the small villages have become empty'. Which village closed first is not known; all of them get 1956.")
EST65 = ("The budget approved on 7 Apr 1964 still pays 'SMALL VILLAGES' "
         "(1,250 a month, a third of the 3,850 of 1961), and in December 1965 Abramovitch wrote 'The villages have "
         "disappeared'; 1965 is the middle of April 1964 to December 1965.")
EST69 = ("In March 1969 the Joint wrote that Beni Mellal and 'a dozen other "
         "schools in similar communities' were still open and proposed closing 'the Lubavitch schools in the small "
         "communities'; by October 1969 the small-town schools were closed. That this school was one of the dozen is "
         "assumed, not documented.")
EST66 = ("Its yeshiva is in the budget of April 1964; in October 1968 "
         "Abramovitch wrote that 'The Lubavitch program is now practically limited to Casablanca' with 'a few Talmudei-Torah "
         "in villages'; 1966 is the middle of April 1964 to October 1968.")
EST53 = ("Under this name it is on no list after the notebook's list of "
         "the summer of 1952, and the Joint's village sheet from July 1953 does not have it; if it is the same school as "
         "the line named in endHow, this record repeats that one.")


def _fr(x):
    return '-' if x == '-' else f"{x:,}"


def _v55(k):
    n, a, b, c = V55[k]
    parts = []
    for when, x in (('July 1953', a), ('February 1954', b), ('January 1955', c)):
        if x is None:
            parts.append(f"not listed in {when}")
        elif x[0] == '-':
            parts.append(f"no grant ('-') but {x[1]} pupils in {when}")
        else:
            parts.append(f"{_fr(x[0])} francs and {x[1]} pupils in {when}")
    return f"'{n}': " + ', '.join(parts) + f" ({V55H})"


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
        out[nb(k)] = dict(endAfter='1963-05', end='1965-12', src=['l61', 'l63', 'b64', 'r65d'], flag=True, est=('1965', EST65),
                          endHow="closed between May 1963 and December 1965: " + _counts61(k) + "; " + _counts63(k) +
                                 "; then " + GONE65 + " Revisit: nothing found yet that names the village between those dates.")
    for k, after, why in (('settat', '1963-05', ''), ('outat', '1963-05', ''), ('jorf', '1963-05', ''), ('rich', '1963-05', ''),
                          ('rissani', '1965-03', "; Abramovitch, Feb-Mar 1965, still counts 'very small children in provincial "
                                                 "communities like Midelt, Erfoud, Risani and elsewhere'"),
                          ('missour', '1964-04', "; 'MISSOUR' is still a line of the 1964 budget (7 Apr 1964)"),
                          ('marrakech', '1964-04', "; 'YESHIVA MARRAKECH' is still a line of the 1964 budget (7 Apr 1964)")):
        out[nb(k)] = dict(endAfter=after, end='1969-10', flag=True, src=['l61', 'l63', 'b64', 'r65', 'r68', 'r69m', 'r69'],
                          est=('1966', EST66) if k == 'marrakech' else ('1969', EST69),
                          endHow="closed between " + {'1963-05': 'May 1963', '1965-03': 'March 1965', '1964-04': 'April 1964'}[after] +
                                 " and October 1969: " + _counts61(k) + "; " + _counts63(k) + why + "; " + MAR69 + "; " +
                                 CASA69 + ". Revisit: no document found yet that names its own closing.")
    for k in ('erfoud', 'ksar-es-souk'):
        out[nb(k)] = dict(endAfter='1965-03' if k == 'erfoud' else '1963-05', end='1969-10', flag=True, est=('1969', EST69),
                          src=['l61', 'l63', 'r65', 'r67', 'r69m', 'r69'],
                          endHow="closed between " + ('March 1965' if k == 'erfoud' else 'May 1963') + " and October 1969 (the last "
                                 "document naming it open, then the first naming it closed; nothing found yet gives its own closing): named "
                                 "among the closed small-town schools: " + CASA69 + ". Before "
                                 "that: " + _counts61(k) + "; " + _counts63(k) + ("; Feb-Mar 1965, 'very small children in "
                                 "provincial communities like Midelt, Erfoud, Risani'" if k == 'erfoud' else '') +
                                 "; Oct 1967, 'Another 300 - 400 children are in small distant villages in the Tefilalet'; " + MAR69 + ".")
    out['mor-midelt'] = dict(endAfter='1965-03', end='1969-10', flag=True, est=('1969', EST69),
                             src=['l61', 'l63', 'b64', 'r65', 'r69m', 'r69'],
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
    # notebook villages that are not on the Dec 1961 table: dated by the Joint's village sheet (1953-55) and list (1960)
    gone60 = (f"not on {V60H}, nor on the table of 31 Dec 1961 ({V60GAP}). The Joint's files in between give the "
              f"villages only as one sum. {M56}; {LATE57}")
    for k, (n, a, b, c) in V55.items():
        rid = 'mor-sidi-rahal' if k == 'sidi-rahal' else nb(k)
        src = ['v55', 'v60', 'l61']
        if k == 'tahasint':
            continue
        if k == 'tondout':
            out[rid] = dict(endAfter='1953-07', end='1954-02', src=src,
                            endHow="closed between July 1953 and February 1954: " + _v55(k) + "; not on the later lists "
                                   "(June 1960, 31 Dec 1961) either.")
        elif k == 'astour-zagora':
            out[rid] = dict(endAfter='1954-02', end='1955-01', src=src,
                            endHow="closed between February 1954 and January 1955: " + _v55(k) + "; not on the later "
                                   "lists (June 1960, 31 Dec 1961) either.")
        elif k == 'ibergouchen':
            out[rid] = dict(endAfter='1954-02', end='1959-10', flag=True, est=('1956', EST56), src=src + ['m56', 'j57', 'd57', 'emig'],
                            endHow="closed between February 1954 and October 1959: " + _v55(k) + "; in January 1955 the "
                                   "sheet has a new line 'Dades Ikergousive', with a handwritten note that looks like the same "
                                   "name, 19 pupils and no grant, which may be this village; " + gone60 + ".")
        elif k in V60NOTEACHER:
            n60, p60 = V60NOTEACHER[k]
            out[rid] = dict(endAfter='1955-01', end='1959-10', flag=True, est=('1956', EST56), src=src + ['m56', 'j57', 'd57', 'emig'],
                            endHow=f"stopped between January 1955 and October 1959: " + _v55(k) + f"; still on {V60H} as "
                                   f"'{n60}' with {p60} pupils, but with no teacher and no salary in any of its three months "
                                   f"({V60Q}); not on the table of 31 Dec 1961. {M56}; {LATE57}.")
        else:
            out[rid] = dict(endAfter='1955-01', end='1959-10', flag=True, est=('1956', EST56), src=src + ['m56', 'j57', 'd57', 'emig'],
                            endHow="closed between January 1955 and October 1959 (the last list naming it, then the next "
                                   "list, which does not): " + _v55(k) + "; " + gone60 + ".")
    for k in NONE55:
        in69 = lastlist(k) == '1953-01'
        out[nb(k)] = dict(endAfter=lastlist(k), end='1953-07' if in69 else '1953-01', src=['v55', 'v60', 'l61'],
                          endHow=("gone between January and July 1953: in the notebook's list of 69 (Av 5712 to January "
                                  "1953), but " if in69 else
                                  "gone by January 1953: not in the notebook's list of 69 (Av 5712 to January 1953), and ") +
                                 "not on " + V55H + " in any of its three months (the sheet's totals are the whole "
                                 "'Villages' line of the Lubavitch budget), nor on the Joint's later lists (June 1960, 31 Dec "
                                 "1961). A missing line is not always a closing: Ksar es-Souk is missing in July 1953 and "
                                 "Aklouf in July 1953 and February 1954, and both come back.")
    for k, what in ALIAS.items():
        out[nb(k)] = dict(endAfter=lastlist(k), end='1961-12', flag=True, est=('1953', EST53), src=['v55', 'v60', 'l61'],
                          endHow="not known: not in the notebook's list of 69 (Av 5712 to January 1953) and not on " + V55H +
                                 " under this name; the sheet has " + what + ", which may be this school. Not on the "
                                 "Joint's later lists (June 1960, 31 Dec 1961) under this name either.")
    out[nb('tahasint')] = dict(
        endAfter='1963-05', end='1965-12', flag=True, est=('1965', EST65), src=['v55', 'v60', 'l61', 'l63', 'b64', 'r65d'],
        endHow="closed between May 1963 and December 1965, read as the school the Joint's lists call 'Tamazent Ouarzazat' "
               "(1953-55), 'Tamassint' (1960) and 'Ouarazate' (1961-63): " + _v55('tahasint') + "; on " + V60H + " as "
               "'Tamassint', 15 pupils and one teacher, paid 10,000, 10,500 and 12,000 francs; on the Joint's tables as "
               "'Ouarazate', 19 pupils on 31 Dec 1961, 31 May 1962 and 24 Oct 1962, and 23 on 1 May 1963 (the only "
               "Ouarzazate school on those tables besides Taourirt and Talmasla, which have their own lines); then " + GONE65 +
               " Revisit: nothing found yet that names it between those dates.")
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
        if rid in cl:
            continue
        cl[rid] = dict(endAfter=lastlist(key), end='1961-12', flag=True, src=['l61', 'j57', 'd57'], endHow='by the end of 1961: ' + NOT61)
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
            if r.get('revisit') == 'End: a window, not a date (see endHow).':
                r.pop('revisit')
        if c.get('est'):  # for the video only; never a documented date
            r['endEstimate'], r['endEstimateHow'] = c['est']
        else:
            r.pop('endEstimate', None)
            r.pop('endEstimateHow', None)
        add = [DOC[s] for s in c['src']]
        if c.get('cpd'):
            import urllib.parse
            add.append('https://chabadpedia.co.il/wiki/' + urllib.parse.quote(c['cpd'].replace(' ', '_')))
        r['sources'] = r.get('sources', []) + [u for u in add if u not in r.get('sources', [])]
    return cl
