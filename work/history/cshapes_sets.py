# The countries on a given day from 1886 on: CShapes 2.0 (data/history-borders-cshapes.geojson; ETH Zurich ICR, CC BY-NC-SA
# 4.0), with its known errors for 1886-1950 put right, and land it leaves out filled from Cliopatria (the owner, Dec 14: CShapes
# from 1886, CShapes-Europe for Europe 1816-1885, Cliopatria before that; no map of the film so far falls in 1816-1885).
#
# CShapes keeps one outline for a country between changes in the state system, so a piece of land that changed hands without
# one is drawn with today's owner all along. Put right here (checked against the Stanford month maps, data/history-borders-
# ww2.topojson, which have these right for 1938-40):
#   - Italy's eastern border 1920-47 (Treaty of Rapallo): Istria, Gorizia's hinterland, Postojna and Idrija Italian; CShapes
#     gives them to Yugoslavia from 1919. From Stanford, Feb 1938.
#   - Fiume Italian 1924-47, Zara and Lagosta (Lastovo) 1920-47, Saseno 1920-47: small hand outlines (approximate).
#   - The Dodecanese (Rhodes ...) Italian 1912-47; CShapes gives them to Greece from 1913. From Stanford, Feb 1938.
#   - Memel German until 1920 (CShapes has it Russian before Lithuania); from Stanford, March 1939 (annexed again then).
#   - Eupen-Malmedy German until 1920; from Stanford, May 1940 (annexed again then).
#   - The Sanjak of Alexandretta (Hatay) in French Syria until Sept 1938 (CShapes has it Turkish from 1923);
#     data/shapes/hatay-sanjak-1938.geojson.
#   - The Tangier zone 1925-40, 1945-56, from Cliopatria.
#   - Land CShapes leaves out (the Arabian interior before Saudi Arabia, Kuwait, Greenland ...) from Cliopatria.
# Not put right: Hlucin (German until 1920; both sets give it to Austria-Hungary); the Saar 1920-35 stays German (de jure).
#
# Names are the ones the clips' colours and labels already use (Cliopatria's: 'Weimar Republic', 'Kingdom of Egypt' ...). A
# colony or mandate is 'Empire|Unit' ('British Africa|Palestine', 'French Africa|Algeria'): a border is drawn between two
# units, and a colour given to the empire applies to each.
#   python3 -I cshapes_sets.py REPO LAND.json FILM.json C1929=1929-09-01 C1908=1915-10-01 ...
#   (writes those sets into FILM.json's 'sets', the way build_film.py / prep_inputs.py make them: 'f' fills on the land, 'b'
#    border lines)
import json, sys, os, datetime as dt
import numpy as np
from shapely.geometry import shape, Polygon, box, Point, mapping
from shapely.ops import unary_union

D = lambda s: dt.date.fromisoformat(s)
def ok(day, a, b): return D(a) <= day < D(b)

def name_of(cs, day):
    """CShapes' name for a unit -> the name the clips use, on that day."""
    if day > D('1950-12-31'): return late_name(cs, day)
    E = lambda s: day < D(s)
    if cs == 'Germany (Prussia)': return 'German Empire' if E('1918-11-09') else 'Weimar Republic' if E('1933-01-30') else 'Nazi Germany'
    if cs == 'Russia (Soviet Union)': return 'Russian Empire' if E('1917-11-07') else 'Russian SFSR' if E('1922-12-30') else 'Union of Soviet Socialist Republics'
    if cs == 'Turkey (Ottoman Empire)': return 'Ottoman Empire' if E('1922-11-01') else 'Republic of Turkey'
    if cs == 'Greece': return 'Second Hellenic Republic' if ok(day, '1924-03-25', '1935-11-03') else 'Kingdom of Greece'
    if cs == 'Italy/Sardinia': return 'Kingdom of Italy' if E('1946-06-02') else 'Republic of Italy'
    if cs == 'France': return 'French Third Republic' if E('1940-07-10') else 'French Fourth Republic'
    if cs == 'Spain': return 'Kingdom of Spain' if E('1931-04-14') else 'Second Spanish Republic' if E('1939-04-01') else 'Francoist Spain'
    if cs == 'Portugal': return 'Kingdom of Portugal' if E('1910-10-05') else 'Portuguese Republic' if E('1926-05-28') else 'Estado Novo'
    if cs == 'Austria': return 'Republic of Austria' if E('1945-04-27') else 'Second Republic of Austria'
    if cs == 'Hungary': return 'Kingdom of Hungary' if E('1946-02-01') else 'Hungary'
    if cs == 'Bulgaria': return 'Kingdom of Bulgaria' if E('1946-09-15') else "People's Republic of Bulgaria"
    if cs == 'Yugoslavia': return 'Kingdom of Yugoslavia' if E('1945-11-29') else 'Socialist Federal Republic of Yugoslavia'
    if cs == 'Poland': return 'Second Polish Republic' if E('1945-06-28') else 'Poland'
    if cs == 'Iceland': return 'Kingdom of Iceland' if E('1944-06-17') else 'Republic of Iceland'
    if cs == 'Ireland': return 'Irish Free State' if E('1937-12-29') else 'Éire'
    if cs == 'Egypt': return 'Khedivate of Egypt' if E('1914-12-19') else 'Sultanate of Egypt' if E('1922-02-28') else 'Kingdom of Egypt'
    if cs == 'Iran (Persia)': return 'Qajar Dynasty' if E('1925-12-15') else 'Pahlavi Dynasty'
    if cs == 'Afghanistan': return 'Emirate of Afghanistan' if E('1926-06-09') else 'Kingdom of Afghanistan'
    if cs == 'Jordan': return 'British Africa|Transjordan' if E('1946-05-25') else 'Kingdom of Jordan'
    if cs == 'Iraq': return 'British Africa|Iraq' if E('1932-10-03') else 'Kingdom of Iraq'
    if cs == 'Syria': return 'French Mandate for Syria and Lebanon|Syria' if E('1946-04-17') else 'Syria'
    if cs == 'Lebanon': return 'French Mandate for Syria and Lebanon|Lebanon' if E('1943-11-22') else 'Lebanon'
    if cs in ('German Federal Republic', 'German Democratic Republic') and E('1949-10-07'): return 'Allied-occupied Germany|' + ('West' if cs[7] == 'F' else 'East')
    if cs in ('Spanish Morocco', 'Spanish West Africa'): return name_of('Spain', day) + '|' + cs
    # (colonies CShapes gives as units of their own, by the empire that held them, as Cliopatria has them)
    if cs in ('Cape Verde', 'Guinea-Bissau', 'Angola', 'Mozambique'): return name_of('Portugal', day) + '|' + cs
    if cs in ('Guadeloupe', 'Martinique'): return name_of('France', day) + '|' + cs
    if cs in ('Kamerun', 'German Togoland'): return 'German Empire|' + cs
    return SAME.get(cs, cs)
SAME = {'Austria-Hungary': 'Austria-Hungary', 'Rumania': 'Kingdom of Romania', 'Serbia': 'Kingdom of Serbia', 'Montenegro': 'Kingdom of Montenegro',
        'Lithuania': 'Republic of Lithuania', 'Latvia': 'Republic of Latvia', 'Estonia': 'Estonia', 'Finland': 'Republic of Finland',
        'Danzig': 'Free City of Danzig', 'Switzerland': 'Swiss Confederation', 'Belgium': 'Kingdom of Belgium', 'Sweden': 'Kingdom of Sweden',
        'Norway': 'Kingdom of Norway', 'Cuba': 'Republic of Cuba', 'Alaska': 'United States of America', 'Hawaii': 'United States of America',
        'Puerto Rico': 'United States of America|Puerto Rico', 'Newfoundland': 'British Colonial Empire|Newfoundland',
        'Palestine': 'British Africa|Palestine', 'Sudan': 'British Africa|Sudan', 'Cyprus': 'British Colonial Empire|Cyprus',
        'Malta': 'British Colonial Empire|Malta', 'Aden': 'British Colonial Empire|Aden', 'Libya': 'Italian Africa|Libya',
        'Eritrea': 'Italian Africa|Eritrea', 'Italian Somaliland': 'Italian Africa|Italian Somaliland', 'Ethiopia': 'Ethiopian Empire',
        'Yemen (Arab Republic of Yemen)': 'Kingdom of Yemen', 'Oman': 'Sultanate of Muscat and Oman', 'United Arab Emirates': 'Trucial States',
        'Saudi Arabia': 'Kingdom of Saudi Arabia', 'India': 'British Raj', 'Haiti': 'Republic of Haiti', 'Colombia': 'Republic of Colombia',
        'Costa Rica': 'Republic of Costa Rica', 'El Salvador': 'Republic of El Salvador', 'Nicaragua': 'Republic of Nicaragua',
        **{c: 'British Colonial Empire|' + c for c in ('Bahamas', 'Barbados', 'Belize', 'Jamaica', 'Trinidad and Tobago')},
        **{c: 'French Africa|' + c for c in ('Cameroon', 'Togo', 'Central African Republic', 'Gabon', 'Congo')},
        **{c: 'British Africa|' + c for c in ('British Cameroons', 'British Togoland')},
        **{c: 'French Africa|' + c for c in ('Algeria', 'Tunisia', 'Morocco', 'Mauritania', 'Mali', 'Senegal', 'Niger', 'Chad', 'Guinea',
                                             'Burkina Faso (Upper Volta)', 'Djibouti', 'Benin', "Cote D'Ivoire")},
        **{c: 'British Africa|' + c for c in ('Gambia', 'Nigeria', 'British Somaliland (Somaliland Republic)', 'Sierra Leone', 'Ghana', 'Kenya', 'Uganda')}}

# ---- after 1950 (the film from 6h on): units from data/history-borders-cshapes-late.geojson, named here, apart from the rules
# above so that the sets up to 1950 come out as before (C1950 keeps 'Kingdom of Romania', 'British Raj' ...: names only the
# tints use, never shown). A colony is its empire's unit ('French Africa|Algeria') until the day it became independent, when
# CShapes starts its unit afresh; then it is its own name.
INDEP = {**{c: ('French Africa', d) for c, d in (('Algeria', '1962-07-05'), ('Tunisia', '1956-03-20'), ('Morocco', '1956-03-02'),
            ('Mauritania', '1960-11-28'), ('Mali', '1960-06-20'), ('Senegal', '1960-06-20'), ('Niger', '1960-08-03'), ('Chad', '1960-08-11'),
            ('Guinea', '1958-10-02'), ('Burkina Faso (Upper Volta)', '1960-08-05'), ('Djibouti', '1977-06-27'), ('Benin', '1960-08-01'),
            ("Cote D'Ivoire", '1960-08-07'), ('Cameroon', '1960-01-01'), ('Togo', '1960-04-27'), ('Central African Republic', '1960-08-13'),
            ('Gabon', '1960-08-17'), ('Congo', '1960-08-15'), ('Madagascar (Malagasy)', '1960-06-26'), ('Comoros', '1975-07-06'))},
         **{c: ('British Africa', d) for c, d in (('Gambia', '1965-02-18'), ('Nigeria', '1960-10-01'), ('Sierra Leone', '1961-04-27'),
            ('British Somaliland (Somaliland Republic)', '1960-06-26'), ('Ghana', '1957-03-06'), ('Kenya', '1963-12-12'), ('Uganda', '1962-10-09'),
            ('Sudan', '1956-01-01'), ('Tanzania (Tanganyika)', '1961-12-09'), ('Zambia', '1964-10-24'), ('Malawi', '1964-07-06'),
            ('Zimbabwe (Rhodesia)', '1965-11-11'), ('Botswana', '1966-09-30'), ('Lesotho', '1966-10-04'), ('Swaziland (Eswatini)', '1968-09-06'),
            ('Mauritius', '1968-03-12'), ('Kuwait', '1961-06-19'), ('Bahrain', '1971-08-15'), ('Qatar', '1971-09-03'),
            ('United Arab Emirates', '1971-12-02'))},
         **{c: ('British Colonial Empire', d) for c, d in (('Cyprus', '1960-08-16'), ('Malta', '1964-09-21'), ('Bahamas', '1973-07-10'),
            ('Barbados', '1966-11-30'), ('Belize', '1981-09-21'), ('Jamaica', '1962-08-06'), ('Trinidad and Tobago', '1962-08-31'),
            ('Guyana', '1966-05-26'), ('Aden', '1967-11-30'), ('East Aden Protectorate', '1967-11-30'), ('Federation of South Arabia', '1967-11-30'),
            ('Zanzibar', '1963-12-10'), ('Sabah (North Borneo)', '1963-09-16'), ('Sarawak', '1963-09-16'), ('Federation of Rhodesia and Nyasaland', '1964-01-01'),
            ('British Cameroons', '1961-10-01'), ('British Togoland', '1957-03-06'))},
         **{c: ('Dutch Colonial Empire', d) for c, d in (('Surinam', '1975-11-25'), ('West Irian (Dutch New Guinea)', '1962-10-01'))},
         **{c: ('Italian Africa', d) for c, d in (('Libya', '1951-12-24'), ('Italian Somaliland', '1960-07-01'), ('Somalia', '1960-07-01'))},
         **{c: ('Belgian Colonial Empire', d) for c, d in (('Congo, Democratic Republic of (Zaire)', '1960-06-30'), ('Rwanda', '1962-07-01'),
            ('Burundi', '1962-07-01'), ('Rwanda-Urundi', '1962-07-01'))}}
PORT = {'Cape Verde': '1975-07-05', 'Guinea-Bissau': '1974-09-10', 'Angola': '1975-11-11', 'Mozambique': '1975-06-25', 'Sao Tome and Principe': '1975-07-12'}
def late_name(cs, day):
    E = lambda s: day < D(s)
    if cs in INDEP and E(INDEP[cs][1]): return INDEP[cs][0] + '|' + cs
    if cs in PORT and E(PORT[cs]): return late_name('Portugal', day) + '|' + cs
    if cs in ('Guadeloupe', 'Martinique', 'French Guyana', 'Reunion', 'French Polynesia', 'New Caledonia and Dependencies'): return late_name('France', day) + '|' + cs
    if cs in ('Spanish Morocco', 'Southern zone of Spanish Morocco', 'Spanish West Africa', 'Spanish Sahara'): return late_name('Spain', day) + '|' + cs
    if cs == 'Puerto Rico': return 'United States of America|Puerto Rico'
    L = {'Russia (Soviet Union)': 'Union of Soviet Socialist Republics' if E('1991-12-21') else 'Russian Federation',
         'France': 'French Fourth Republic' if E('1958-10-04') else 'French Fifth Republic',
         'Spain': 'Francoist Spain' if E('1975-11-22') else 'Kingdom of Spain',
         'Portugal': 'Estado Novo' if E('1974-04-25') else 'Portuguese Republic',
         'Greece': 'Kingdom of Greece' if E('1973-06-01') else 'Hellenic Republic',
         'Egypt': 'Kingdom of Egypt' if E('1953-06-18') else 'Egypt',
         'Iraq': 'Kingdom of Iraq' if E('1958-07-14') else 'Iraq',
         'Iran (Persia)': 'Pahlavi Dynasty' if E('1979-02-11') else 'Islamic Republic of Iran',
         'Afghanistan': 'Kingdom of Afghanistan' if E('1973-07-17') else 'Afghanistan',
         'Bulgaria': "People's Republic of Bulgaria" if E('1990-11-15') else 'Bulgaria',
         'Yugoslavia': 'Socialist Federal Republic of Yugoslavia' if E('1992-04-27') else 'Federal Republic of Yugoslavia',
         'German Federal Republic': 'German Federal Republic' if E('1990-10-03') else 'Germany',
         'Turkey (Ottoman Empire)': 'Republic of Turkey', 'Italy/Sardinia': 'Republic of Italy', 'Rumania': 'Romania',
         'Austria': 'Second Republic of Austria', 'Iceland': 'Republic of Iceland', 'Ireland': 'Ireland', 'Jordan': 'Kingdom of Jordan',
         'Alaska': 'United States of America', 'Hawaii': 'United States of America', 'India': 'India',
         'Ethiopia': 'Ethiopian Empire' if E('1974-09-12') else 'Ethiopia',
         'Yemen (Arab Republic of Yemen)': 'Kingdom of Yemen' if E('1962-09-26') else 'Yemen Arab Republic' if E('1990-05-22') else 'Yemen',
         'Oman': 'Sultanate of Muscat and Oman' if E('1970-08-09') else 'Oman'}
    if cs in L: return L[cs]
    n = SAME.get(cs, cs)
    return cs if '|' in n else n           # (a colony of SAME's, independent by 1951 or gone: its own name)

# ---- the whole world from 1947 on (the film from 1947 to today on one world map, g1947: the owner, Dec 17, "the whole world
# needs to be shown for the rest of it"): units from data/history-borders-cshapes-world.geojson (1946-2019), named as after
# 1950 (late_name) on every day, so that nothing is renamed at the turn of 1951, with the colonies of 1947 that late_name
# does not know under their empire until independence
COLONY = {'Myanmar (Burma)': ('British Colonial Empire', '1948-01-04'), 'Sri Lanka (Ceylon)': ('British Colonial Empire', '1948-02-04'),
          'Malaysia': ('British Colonial Empire', '1957-08-31'), 'Singapore': ('British Colonial Empire', '1963-09-16'),
          'Brunei': ('British Colonial Empire', '1984-01-01'), 'Fiji': ('British Colonial Empire', '1970-10-10'),
          'Solomon Islands': ('British Colonial Empire', '1978-07-07'), 'Maldives': ('British Colonial Empire', '1965-07-26'),
          'Newfoundland': ('British Colonial Empire', '1949-03-31'), 'Palestine': ('British Africa', '1948-05-14'),
          'Eritrea': ('British Africa', '1952-09-15'), 'India': ('British Raj', '1947-08-15'),
          'Vietnam (Annam/Cochin China/Tonkin)': ('French Colonial Empire', '1954-07-21'), 'Laos': ('French Colonial Empire', '1953-10-22'),
          'Cambodia (Kampuchea)': ('French Colonial Empire', '1953-11-09'), 'Indonesia': ('Dutch Colonial Empire', '1949-12-27'),
          'Namibia': ('South Africa', '1990-03-21'), 'Papua': ('Australia', '1975-09-16'),
          'New Guinea (German New Guinea) (Kaiser Wilhelmsland)': ('Australia', '1975-09-16'), 'Papua New Guinea': ('Australia', '1975-09-16'),
          'East Timor': ('Estado Novo', '1975-11-28'), 'Equatorial Guinea': ('Francoist Spain', '1968-10-12')}
def world_name(cs, day):
    if cs in COLONY and day < D(COLONY[cs][1]): return COLONY[cs][0] + ('' if cs == 'India' else '|' + cs)
    if cs == 'German Federal Republic' and day < D('1949-09-21'): return 'Allied-occupied Germany|West'
    if cs == 'German Democratic Republic' and day < D('1949-10-07'): return 'Allied-occupied Germany|East'
    return late_name(cs, day)

class Sets:
    def __init__(self, repo, land=None, world=False):
        self.world = world
        if world:                                   # (one set of units for every day, the world's)
            wp = os.path.join(repo, 'data/history-borders-cshapes-world.geojson')
            self.cs = self.late = [(f['properties'], shape(f['geometry']).buffer(0)) for f in json.load(open(wp))['features']]
        else:
            self.cs = [(f['properties'], shape(f['geometry']).buffer(0)) for f in json.load(open(os.path.join(repo, 'data/history-borders-cshapes.geojson')))['features']]
            lp = os.path.join(repo, 'data/history-borders-cshapes-late.geojson')   # (units alive 1951-2019, the whole world)
            self.late = [(f['properties'], shape(f['geometry']).buffer(0)) for f in json.load(open(lp))['features']] if os.path.exists(lp) else []
        self.clio = self._topo(os.path.join(repo, 'data/history-borders.topojson'))
        self.stan = self._topo(os.path.join(repo, 'data/history-borders-ww2.topojson'))
        self.hatay = shape(json.load(open(os.path.join(repo, 'data/shapes/hatay-sanjak-1938.geojson')))['features'][0]['geometry'])
        self.land = land
    @staticmethod
    def _topo(path):
        T = json.load(open(path)); sc, tr = T['transform']['scale'], T['transform']['translate']; arcs = []
        for a in T['arcs']:
            c = np.cumsum(np.asarray(a, float), axis=0); arcs.append(list(zip(c[:, 0] * sc[0] + tr[0], c[:, 1] * sc[1] + tr[1])))
        def ring(ix):
            out = []
            for i in ix: p_ = arcs[i] if i >= 0 else arcs[~i][::-1]; out += p_ if not out else p_[1:]
            return out
        out = []
        for g in T['objects']['borders']['geometries']:
            if g.get('type') not in ('Polygon', 'MultiPolygon'): continue
            ps = [Polygon(ring(pg[0]), [ring(r) for r in pg[1:]]).buffer(0) for pg in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']])]
            out.append((g.get('properties', {}), unary_union(ps)))
        return out
    def clio_at(self, y):
        by = {}
        for p, g in self.clio:
            if p.get('Type') == 'POLITY' and not p['Name'].startswith('(') and p['FromYear'] <= y <= p['ToYear']: by.setdefault(p['Name'], []).append(g)
        return {n: unary_union(v) for n, v in by.items()}
    def stan_at(self, month, name):
        return unary_union([g for p, g in self.stan if p['date'] == month and p['name'] == name])

    def polities(self, day):
        """{name: shapely geometry, lon/lat} on that day (1886-1950)."""
        P = {}
        for p, g in (self.cs if day <= D('1950-12-31') else self.late):
            if D(p['start']) <= day <= D(p['end']):
                n = (world_name if self.world else name_of)(p['name'], day); P[n] = P[n].union(g) if n in P else g
        GIVEN = []
        def give(region, to):                       # region (lon/lat) to the unit 'to', taken from every other unit
            if region.is_empty: return
            GIVEN.append(region)
            for n in list(P):
                if n != to and P[n].intersects(region): P[n] = P[n].difference(region)
            P[to] = P[to].union(region) if to in P else region
        ita, ger, syr = name_of('Italy/Sardinia', day), name_of('Germany (Prussia)', day), name_of('Syria', day)
        if ok(day, '1920-11-12', '1947-09-15'):
            give(self.stan_at('1938-02-28', 'Italy').intersection(box(12.9, 44.6, 14.7, 46.8)), ita)     # Istria, the Julian March
            yu = unary_union([P[n] for n in P if n != ita])
            # Zara, Lagosta, and Lussino (Losinj) with the south of Cherso (Cres), which Stanford's coarse islands miss
            for b in ((15.17, 44.07, 15.31, 44.16), (16.70, 42.70, 17.00, 42.80), (14.20, 44.40, 14.53, 44.95)):
                give(yu.intersection(box(*b)), ita)
            if 'Albania' in P: give(P['Albania'].intersection(box(19.24, 40.47, 19.31, 40.53)), ita)  # Saseno
        if ok(day, '1924-03-16', '1947-09-15'):                                                            # Fiume (west of the Rjecina)
            give(Polygon([(14.36, 45.335), (14.39, 45.37), (14.43, 45.37), (14.447, 45.345), (14.447, 45.325), (14.40, 45.32)]), ita)
        if ok(day, '1912-05-04', '1947-03-31'):                                                            # the Dodecanese
            give(self.stan_at('1938-02-28', 'Italy').intersection(box(26.0, 35.35, 29.8, 37.6)), ita)
        if day < D('1920-02-15'): give(self.stan_at('1939-03-31', 'Germany').intersection(box(20.8, 54.95, 23.0, 56.05)), ger)   # Memel
        if day < D('1920-09-20'):
            be = P.get('Kingdom of Belgium')
            if be is not None: give(self.stan_at('1940-05-31', 'Germany').intersection(box(5.75, 50.15, 6.45, 50.80)).intersection(be), ger)  # Eupen-Malmedy
        if ok(day, '1923-07-24', '1938-09-02') and syr in P: give(self.hatay, syr)
        cl = self.clio_at(day.year)
        if (ok(day, '1925-06-01', '1940-06-14') or ok(day, '1945-10-11', '1956-10-29')) and 'Tangier International Zone' in cl:
            give(cl['Tangier International Zone'], 'Tangier International Zone')
        if self.land is not None:                   # land CShapes leaves out, from Cliopatria (the largest overlap)
            have = unary_union(list(P.values())).buffer(0.05)
            gap = self.land.difference(have)
            for q in getattr(gap, 'geoms', [gap]):
                if q.geom_type != 'Polygon' or q.area < 0.05: continue
                # (split by Cliopatria's countries there: Kuwait apart from Nejd; a sliver left over goes to the one beside it)
                parts = [(q.intersection(g), n) for n, g in cl.items() if g.intersects(q)]; parts = [(a, n) for a, n in parts if a.area > 0.02]
                if not parts: continue
                rest = q.difference(unary_union([a for a, _ in parts]))
                # (a piece Cliopatria gives to an empire goes to that empire's unit beside it: the strip south of Transjordan,
                #  'British Africa' there, is Transjordan's, with no line between)
                def own(a, n):
                    nb = [(P[k].intersection(a.buffer(0.06)).area, k) for k in P if (k == n or k.startswith(n + '|')) and P[k].intersects(a.buffer(0.06))]
                    return max(nb)[1] if nb else n
                for a, n in parts: give(a, own(a, n))
                if not rest.is_empty: a, n = max(parts, key=lambda t: t[0].area); give(rest, own(rest, n))
        # slivers: a small detached piece of a unit, left beside a hand-fixed region (outside it) and lying mostly along another
        # unit, goes to that unit: where a fix's line, from another map, meets CShapes' line (strips of 'Turkey' along Hatay's
        # edge with Syria, Yugoslav bits round Istria, Greek rims round the Dodecanese islands, Russian bits in Memel). A piece
        # a fix gave (Zara, Fiume, Lussino, Calino) or one far from any fix (Point Roberts) is never moved; islands touch no one
        GU = unary_union(GIVEN) if GIVEN else None
        for n in list(P):
            if GU is None: break
            parts = list(getattr(P[n], 'geoms', [P[n]]))
            if len(parts) < 2: continue
            big = max(parts, key=lambda q: q.area)
            for q in parts:
                if q is big or q.area > 0.02 or q.distance(GU) > 0.05 or q.intersection(GU).area > 0.5 * q.area: continue
                best, bl = None, 0.0
                for k, h in P.items():
                    if k == n or not box(*h.bounds).intersects(box(*q.buffer(0.02).bounds)): continue
                    l = q.exterior.intersection(h.buffer(0.01)).length
                    if l > bl: best, bl = k, l
                if best and bl > 0.5 * q.exterior.length:
                    P[n] = P[n].difference(q.buffer(1e-9)); P[best] = P[best].union(q)
        return {n: g for n, g in P.items() if not g.is_empty}

# ---- a border set as build_film.py / prep_inputs.py make it: fills on the land (each country spread 0.2 deg into land no
# country covers, so no coast is left unfilled), and the lines where two countries meet on land
def rnd(c, n=3): return [round(c[0], n), round(c[1], n)]
def rings(g):
    out = []
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type == 'Polygon' and p.area > 2e-4:
            out.append([[rnd(c) for c in p.exterior.coords]] + [[rnd(c) for c in i.coords] for i in p.interiors if i.length > 0.05])
    return out
def make_set(P, land, BB=box(-130, 10, 75, 75)):
    P = {n: g.intersection(BB) for n, g in P.items()}; P = {n: g for n, g in P.items() if not g.is_empty and g.area > 0.0005}
    allp = unary_union(list(P.values())); X = {}
    BX = {n: box(*g.bounds) for n, g in P.items()}
    for n, g in P.items():
        # (only the units near it can take anything from it: the same result as all the others, much faster on the world)
        near = box(*g.buffer(0.25).bounds)
        others = unary_union([h for k, h in P.items() if k != n and BX[k].intersects(near)])
        X[n] = g.union(g.buffer(0.2).difference(allp)).difference(others).intersection(land)
    # a gap between two units (where a hand fix's line, from another map, meets CShapes' line) is taken by both: each piece of
    # it goes to the one nearer, so no two countries overlap (the line between them was drawn twice, a little apart)
    ns = list(X)
    for i in range(len(ns)):
        for j in range(i + 1, len(ns)):
            a, b = ns[i], ns[j]
            if X[a].is_empty or X[b].is_empty or not box(*X[a].bounds).intersects(box(*X[b].bounds)): continue
            o = X[a].intersection(X[b])
            for q in getattr(o, 'geoms', [o]):
                if q.geom_type != 'Polygon' or q.area == 0: continue
                c = q.representative_point(); lose = a if P[a].distance(c) > P[b].distance(c) else b
                X[lose] = X[lose].difference(q.buffer(1e-9))
    fills = [{'n': n, 'r': rings(g)} for n, g in X.items() if not g.is_empty]
    lines = []; names = list(P); lb = land.buffer(-0.03)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = P[names[i]], P[names[j]]
            if not BX[names[i]].buffer(0.06).intersects(BX[names[j]]) or not a.buffer(0.05).intersects(b): continue
            s = a.boundary.intersection(b.buffer(0.03)).intersection(lb)
            for l in getattr(s, 'geoms', [s]):
                if l.geom_type == 'LineString' and l.length > 0.3: lines.append([rnd(c) for c in l.coords])
    return {'f': fills, 'b': lines, 'l': []}

if __name__ == '__main__':
    # (BOX=W,S,E,N among the sets: the region to make them for, lon/lat; 130W-75E, 10N-75N by default. C1967, for m1967 out
    #  to Los Angeles: BOX=-170,5,75,80)
    repo, landp, filmp = sys.argv[1:4]
    bx = next((box(*map(float, a.split('=')[1].split(','))) for a in sys.argv[4:] if a.startswith('BOX=')), box(-130, 10, 75, 75))
    land = unary_union([shape(f['geometry']).buffer(0) for f in json.load(open(landp))['features']]).intersection(bx).buffer(0)
    S = Sets(repo, land, world='WORLD=1' in sys.argv[4:])   # (WORLD=1: the world's units and names, for g1947)
    film = json.load(open(filmp)) if os.path.exists(filmp) else {'sets': {}}
    for kv in sys.argv[4:]:
        if kv.startswith('BOX=') or kv.startswith('WORLD='): continue
        key, day = kv.split('='); P = S.polities(D(day)); film['sets'][key] = make_set(P, land, bx)
        print(key, day, len(film['sets'][key]['f']), 'fills', len(film['sets'][key]['b']), 'border lines', flush=True)
    json.dump(film, open(filmp, 'w'), separators=(',', ':'))
