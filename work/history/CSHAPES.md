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

## Wrong in CShapes (would need fixing by hand)
- 1915: Memel Russian (German until 1920); Eupen Belgian (German until 1920).
- 1915 and 1929: Rhodes Greek (Italian 1912-47).
- 1929: Fiume Yugoslav (Italian from 1924); Hatay (Antakya) Turkish (French Syria until 1938-39); no Tangier zone.
- 1915 and 1929: the Arabian interior is left blank, about 2.2 million km2 (no Hejaz, Nejd, Jabal Shammar or Kuwait); fill
  from Cliopatria. 1947: Kuwait blank.
- 1947: Germany already split into the two later states and Korea into two (both 1948-49): relabel as occupation zones.
- Both miss Zara (Italian 1920-47).
- The Europe set has the same errors (Memel 1915, Eupen 1915, Rhodes, Fiume) and gives all of Teschen to Czechoslovakia.

## License
CShapes: CC BY-NC-SA 4.0 (non-commercial, credit, share-alike). Cliopatria: CC BY 4.0.

## What the switch takes
New border sets for each scene date from CShapes (build_film.py's clio_slice, journey.py country_middles, the NICE names and
the journeys' tints are keyed to Cliopatria's polity names), Arabia filled from Cliopatria, the fixes above, then the 1915
and 1929 maps rebuilt and every clip checked again. 1939-40 stay on the Stanford month maps.
