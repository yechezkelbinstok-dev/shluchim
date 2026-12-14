# CShapes 2.0 against Cliopatria (Dec 14)

The owner asked whether the maps should use CShapes: Cliopatria before 1816, CShapes-Europe from 1816 (for Europe), and
CShapes 2.0 for everywhere from 1886. Checked on the downloads from icr.ethz.ch (CShapes 2.0, 1886-2019, 710 units with
start and end dates to the day; the Europe set, 1806-2023 by year, with Holder and Status: colony, mandate, occupied ...),
against our copy of Cliopatria v0.2.2 (data/history-borders.topojson, simplified with mapshaper interval=1500).

## Lines
CShapes is far more detailed than our copy of Cliopatria: 21-33 points per 100 km of border against 3-5 (Germany -
Czechoslovakia, Poland - Lithuania, Latvia - Lithuania, France - Switzerland, Poland - USSR, all 1929). Side by side for
Eretz Yisroel, the Baltic and Czechoslovakia in 1929, ours is visibly a few straight strokes. (Our copy was simplified by us;
the original Cliopatria was not compared.)

## Right in CShapes, wrong in Cliopatria
- 1915: Lemberg (Galicia) and Czernowitz (Bukovina) Austrian; Cliopatria has them Russian.
- 1929: Palestine, Transjordan, Iraq, Syria and Lebanon each their own unit; Cliopatria lumps the British ones as "British
  Africa", so there is no line between Eretz Yisroel and Transjordan.
- 1929: Narva Estonian (Cliopatria: USSR); Teschen split, Cieszyn Polish and Cesky Tesin Czechoslovak (Cliopatria: Germany).
- 1929: the Saar German (de jure; League of Nations rule 1920-35); Cliopatria paints it French.

## Wrong in CShapes (fixed by hand in cshapes_sets.py)
CShapes keeps one outline for Italy 1919-2019, one for Turkey 1923-2019 and one for Greece 1919-2019, so it misses the
changes in between. Found on a second, closer pass (Dec 14), all checked against Stanford's 1938 map and the treaties:
- 1915: Memel Russian (German until 1920): given to Germany (Stanford 1939-03 Germany there).
- 1915: Eupen-Malmedy Belgian (German until 1920): given to Germany (Stanford 1940-05 Germany there).
- 1920-47: Istria and the Julian March (Pola, Abbazia, Postojna, Idrija) Yugoslav: Italian (Stanford 1938-02 Italy there).
- 1920-47: Zara, Lagosta (Lastovo) and Lussino (Losinj) Yugoslav, Saseno Albanian: Italian. 1924-47: Fiume Yugoslav: Italian (by hand: neither
  set has it).
- 1912-47: the Dodecanese (Rhodes) Greek: Italian (Stanford 1938-02).
- 1923-39: Hatay (Antakya) Turkish: French Syria until 2 Sep 1938 (Natural Earth's Hatay, data/shapes/hatay-sanjak-1938.geojson).
- 1925-40 and 1945-56: no Tangier zone: Cliopatria's.
- 1915 and 1929: the Arabian interior blank, about 2.2 million km2 (no Hejaz, Nejd, Jabal Shammar), and Kuwait: filled from
  Cliopatria, each piece split by Cliopatria's countries (so Kuwait stays Kuwait), a stray piece joined to the mandate it
  touches (the strip south of Transjordan).
- 1947 (not built yet): Germany already split into the two later states and Korea into two (both 1948-49): named as
  occupation zones (Allied-occupied Germany|West, |East).
- Not fixed: Hlucin (Czechoslovak from 1920; both sets keep it German). The Europe set has the same errors and gives all of
  Teschen to Czechoslovakia.

## What was done (Dec 14)
- `cut_cshapes.py`: CShapes 2.0 units alive 1886-1950 in the film's box, to data/history-borders-cshapes.geojson.
- `cshapes_sets.py`: the border sets for a day, under the clips' names (Weimar Republic, Second Polish Republic ...; a colony
  or mandate as 'Empire|Unit', e.g. 'British Africa|Palestine', coloured as its empire with a border of its own), with the
  fixes above, gaps between units given to the nearer one (no two countries overlap). Writes them into film.json:
  `python3 -I cshapes_sets.py REPO land.json film.json C1929=1929-09-01 C1908=1915-10-01`.
  (C1908 keeps its key; it now holds the borders of October 1915: Albania, the Balkan Wars' gains, Montenegro a kingdom.)
- Maps rebuilt in the work folder: `journey/main1929/reborder.py` (new fills on a built map), `merge_borders.py` (now joins
  the pieces into whole lines), then `pale.py w1915` (the 1915 front and held areas) and `zones1915.py`; for the Riga-to-Riga
  maps `main1929/fix_border_ends.py`.
- Sources for the film description: work/video/CREDITS.md.
