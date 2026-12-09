# Batch od-02 (Dec 9): what the 1984 and 1986 Jewish Directory and Almanac's "Lubavitch Centers / Chabad" lists add,
# read from the owner's screenshots (work/founding-years/olddir/almanac-1984.tsv, almanac-1986-diff.txt).
# python3 -I work/founding-years/tools/olddir/od02.py > work/founding-years/batches/od-02.json
# then: python3 work/founding-years/add.py < work/founding-years/batches/od-02.json
# One year changes (Porto Alegre: a later couple's year -> the founder's). The rest are notes and 'earlier' places
# where the 1984 list shows a Chabad house in the same city before our year: the years are left for the owner.
import copy, json

fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
B84 = 'https://archive.org/details/jewishdirectorya0000unse'
B86 = 'https://archive.org/details/jewishdirectorya00till'


def a84(line):
    return ("The Jewish Directory and Almanac (1984), its list 'Lubavitch Centers / Chabad', pp. 80-81 (" + B84 +
            "; a lending copy, read from the owner's screenshots, Dec 9): '" + line + "'")


def a86(line):
    return ("The Jewish Directory and Almanac (1986 edition, printed 1985), 'Lubavitch Centers / Chabad', p. 82 (" +
            B86 + "; read from the owner's screenshots, Dec 9): '" + line + "'")


out = {}


def put(i, **kw):
    e = copy.deepcopy(fy[i])
    before = e.get('note') or ''
    note = kw.pop('note')
    add_earlier = kw.pop('add_earlier', None)
    if ('year' in kw and kw['year'] != e.get('year')) or ('confidence' in kw and kw['confidence'] != e.get('confidence')):
        was = e.get('confidence')
        was = f"{(was or '').upper()} {e.get('year')}" if e.get('year') else (was or 'none')
        note = note + (f" Before: {was}. {before}" if before else '')
    else:
        note = before + ' ' + note
    e.update(kw)
    if add_earlier:
        e['earlier'] = (e.get('earlier') or []) + add_earlier
    e['note'] = note.strip()
    out[i] = e


def early(where, line, until=None, frm=None, src=B84, note='listed in the 1984 directory'):
    return [{"where": where, "from": frm, "until": until, "source": src, "note": note + ": '" + line + "'"}]


FLAG = ' Not changed; for the owner (is this the same place, or an earlier house that closed?).'

# --- the one year that changes ---
put('117767', year=1980, how='list', confidence='low', source='https://therebbesimpact.com/',
    note="therebbesimpact.com, from Merkos L'Inyonei Chinuch's records: its 'Shliach / Emissary' records for Porto "
         "Alegre include 'Mendel & Miriam Liberow' (1980) as well as 'Shmuel & Reisel Binjamini' (2005). Rabbi "
         "Mendel Liberow is this house's founder and still its director: Câmara Municipal de Porto Alegre, news "
         "page 'Rabino Mendel Liberow recebe diploma de Honra ao Mérito' "
         "(https://www.camarapoa.rs.gov.br/noticias/rabino-mendel-liberow-recebe-diploma-de-honra-ao-merito; read "
         "through Firecrawl, the quotes checked on the page): 'O fundador da Sinagoga Beit Lubavitch de Porto "
         "Alegre, rabino Mendel Liberow' (in the Bom Fim quarter). " +
         a84('Beit Chabad | F. Felipe Camarao 72 #Apt. 22, Porto Alegre | Rio Grande do Sul | BZ | 25-5966') +
         ": so a Beit Chabad was there by 1984, and 2005 is a later couple's year. LOW: only the Merkos record "
         "gives 1980; the council page says the rabbi 'vem desenvolvendo há 26 anos no Estado' his work (the page "
         "has no year; a Tuesday 3 April under Mayor Fortunati, 2010-2017, is 2012, which gives about 1986, but "
         "the 1984 list already has the Beit Chabad). Whether the 1984 Beit Chabad (an apartment) was the "
         "Liberows' is not stated.",
    people=[{"name": "Rabbi Mendel Liberow", "role": "founder", "from": "1980",
             "note": "Merkos's record; 'o fundador' (Câmara Municipal, 2012)"},
            {"name": "Miriam Liberow", "role": "founder", "from": "1980"},
            {"name": "Rabbi Shmuel Binjamini", "role": "shliach", "from": "2005", "note": "Merkos's record"},
            {"name": "Reisel Binjamini", "role": "shliach", "from": "2005"}])

# --- outside the US: the 1984 list before our year ---
L = 'Beit Chabad | R. Americo Diamantino, 78, Bello Horizonte | Minas Gerais | BZ | 221-9966'
put('117762', note=a84(L) + ': a Beit Chabad in Belo Horizonte two years before 1986, the Katris\' year.' + FLAG,
    add_earlier=early('Beit Chabad, R. Américo Diamantino 78, Belo Horizonte', L))
L = 'Chabad House, Rabbi Y. Hecht | 1059 Dougall | Windsor | ON | (519) 258-1225'
put('1851659', note=a84(L) + ': an earlier Chabad House in Windsor, 25 years before the Galperins (2009).' + FLAG,
    add_earlier=early('Chabad House, 1059 Dougall Avenue, Windsor (Rabbi Y. Hecht)', L))
L = 'Dr. Y. Block | 1059 Williams Street | London | ON | (519) 439-4820'
put('117792', note=a84(L) + ': Dr. Block was already Lubavitch\'s address in London by 1984, before the 1986 '
                            'Chabad House.' + FLAG,
    add_earlier=early('Dr. Y. Block, 1059 Williams Street, London (his address, the listing for London)', L,
                      until=1986))
L1 = 'Rabbi C. Sued | Moliere 311 P.B. | MX | 5 D.F. | 424-6962'
L2 = 'Rabbi S. Schabbes | Moliere 88-301 | MX | 507 | 424-6962'
put('6260059', note=a84(L1) + "; and '" + L2 + "' (the same phone): Lubavitch had a Mexico City address in 1984, "
                    "against Chabadpedia's 'permanent activity first began in 5760'." + FLAG,
    add_earlier=early('Molière, Polanco, Mexico City (Rabbi C. Sued; Rabbi S. Schabbes)', L1 + "; '" + L2))
L = 'Rabino R. Blumenfeld | R. Santa Clara | Rio de Janeiro | BZ | ZC07 | 236-0249'
put('117760', note=a84(L) + ': a Lubavitch address in Rio by 1984, before the 1988 of Merkos\'s record.' + FLAG,
    add_earlier=early('Rabbi R. Blumenfeld, Rua Santa Clara, Rio de Janeiro', L))
L = 'Chabad of Sandton | PO Box 7861, Gallo Manor 2052 | Sandton | SA'
put('118415', note=a84(L) + ': a Chabad of Sandton by 1984; not shown to be this house (Strathavon).' + FLAG)
L = 'Lubavitch | 43 Thompson Street | Wellington 1 | NZ | 044-715'
put('6776293', note=a84(L) + ': a Lubavitch address in Wellington in 1984; not shown to be this house.')
L = 'JABAD LUBAVITCH D. P. GARAT 437 (3200) CONCORDIA, E. RIOS AG (045) 215-995'
put('3418334', note=a86(L) + ' (not in the 1984 list): the earlier Kapeluschnik house, as above.',
    add_earlier=early('Jabad Lubavitch, D. P. Garat 437, Concordia (Rabbi Yisroel and Miriam Kapeluschnik)', L,
                      frm=1982, until=2000, src=B86, note='listed in the 1986 edition'))
put('117748', note=a86('JABAD LUBAVITCH LAMADRID 752 (4000) TUCUMAN AG (081) 225-429') +
    ' (not in the 1984 list, which was compiled earlier).')

# --- in the US: the 1984 list before our year ---
US = [
    ('117962', 'Chabad House | 1801 Sigmi Chi | Albuquerque | NM | 87106 | (505) 242-2231',
     'Chabad House, 1801 Sigma Chi Road NE, Albuquerque (by the University of New Mexico)',
     'a Chabad House in Albuquerque eight years before 1992.'),
    ('117609', 'Chabad House | 2923 University Avenue | Des Moines | IA | 50311 | (515) 277-0770',
     'Chabad House, 2923 University Avenue, Des Moines (by Drake University)',
     'a Chabad House in Des Moines eight years before 1992.'),
    ('349392', 'House of Tradition | 57 East 14th Avenue | Columbus | OH | 43201 | (614) 294-3296',
     'House of Tradition, 57 East 14th Avenue, Columbus (by Ohio State)',
     'a student house by Ohio State in the Lubavitch list, seven years before 1991.'),
    ('117720', 'Chabad House | 315 South Bellfield, Room 416 | Pittsburgh | PA | 15213 | (412) 681-6472',
     'Chabad House, 315 South Bellefield Avenue, Room 416, Pittsburgh (in Oakland, by Pitt)',
     'a Chabad House by the campus four years before 1988.'),
    ('117571', 'Chabad House | 2415 Van Ness Avenue, #203 | San Francisco | CA | 94109 | (415) 928-0165',
     'Chabad House, 2415 Van Ness Avenue #203, San Francisco',
     'a Chabad House in San Francisco before the Langers moved there in 1985.'),
    ('117733', 'Friends of Lubavitch | 3924 Persimmon Drive | Fairfax | VA | 22031 | (703) 323-0233',
     'Friends of Lubavitch, 3924 Persimmon Drive, Fairfax',
     'a Lubavitch address in Fairfax seven years before 1991.'),
    ('1008423', 'Chabad House | CTR217, UC Box 2463, University of South Florida | Tampa | FL | 33617 | (813) 971-6768',
     'Chabad House, University of South Florida (CTR 217, UC Box 2463)',
     'a Chabad House at USF 25 years before the Backmans (2009).'),
    ('117703', "Chabad House | 1636 Summit Road | Cincinnati | OH | 45237 | (513) 821-5100'; and 'Lubavitch | 1542 "
               "Beaverton | Cincinnati | OH | 45237 | (513) 761-5200",
     'Chabad House, 1636 Summit Road, and Lubavitch, 1542 Beaverton Avenue, Cincinnati (Roselawn)',
     'Chabad in Cincinnati six years before the Mangels (1990); not shown to be this house in Blue Ash.'),
    ('117632', 'Shalom House | 68 Smith Road | Milton | MA | 02186 | (617) 333-0477',
     'Shaloh House, 68 Smith Road, Milton',
     "a Shaloh House south of Boston three years before Rabbi Gurkow's 1987."),
    ('118000', 'Lubavitch | 17 Morton | New London | CT | 06320 | (203) 444-1005',
     'Lubavitch, 17 Morton Street, New London',
     'a Lubavitch address in New London 16 years before the 2000 filing (whose it was is not stated; Rabbi '
     'Sternberg directs this house).'),
]
for i, line, where, what in US:
    put(i, note=a84(line) + ': ' + what + FLAG, add_earlier=early(where, line))

L = 'Lubavitch Center | 915 W. 14th Street | Tempe | AZ | 85281 | (602) 966-4649'
put('118615', note='Also ' + a84(L) + ': a Lubavitch Center by ASU by 1984 too.',
    add_earlier=early('Lubavitch Center, 915 W. 14th Street, Tempe', L))
L = 'Chabad House | 1540 Albenga Avenue | Coral Gables | FL | 33146 | (305) 661-7642'
put('118534', note=a84(L) + ': the earlier Chabad House at UM was still there in 1984.')
L = 'Chabad House | 2101 Neuces Avenue | Austin | TX | 78705 | (512) 472-3900'
put('536472', note=a84(L) + ': the campus Chabad House was there in 1984 (2101 Nueces Street).')

# --- the 1984 list agrees with our year, and adds an early address ---
L = 'Chabad Lubavitch | 3348 Stoneridge Lane | Mountainbrook | AL | 35243 | (205) 967-4417'
put('117538', note=a84(L) + ': Chabad was in the Birmingham area by 1984, which agrees with the early 1980s '
                            '(and not 1987).')
L = 'Chabad of Conejo | 741 Lakefield Road #E | Westlake Village | CA | 91361 | (805) 497-9635'
put('117541', note=a84(L) + ': its early address (the Hebrew School later there became Chabad of Westlake '
                            'Village, 117579).',
    add_earlier=early('741 Lakefield Road #E, Westlake Village', L))
L = 'Friends of Lubavitch | 409 Grand Avenue, #7 | Englewood | NJ | 07631 | (201) 568-9423'
put('117660', note=a84(L) + ': its address in 1984 (Englewood, not yet Teaneck).',
    add_earlier=early('Friends of Lubavitch, 409 Grand Avenue #7, Englewood', L))

json.dump(out, __import__('sys').stdout, ensure_ascii=False, indent=1)
