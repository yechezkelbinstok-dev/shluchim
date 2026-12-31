# What the pass of Dec 31, 2026 broke on the family tree, and what was done about it

All of it is dealt with and live. How to look for more: `../audit.py` and "Checks" in `WHERE-IT-STOPPED.md`.

## What went wrong
- **People joined by name alone** (`isx`, fixes.txt blocks twice-10, twice-11): a listing on the map and an article's son-in-law of the same name were made one. Undone where the wives' maiden names or the fathers differ: Fogelman of Shrewsbury (née Cohen) and Rosenfeld's son-in-law; Wells of Auburn (née Laber) and Mendelsohn's son-in-law.
- **A wife given to the wrong man of a name on the map** (data/maiden-names.json, data/fathers.json): Shuchat of Montreal is Miri née Hus, Segal of Mishmar David née Jurkowicz, Levi Plotkin of Parkland is Avrohom of Markham's son.
- **Parents lost** when two listings were joined or parted (Herson, Blank, Okunov, Lewin, Rodal, Stolik, about 210 couples on the map in all): tied again.
- **"has one"**: a father typed in by his name alone, though he stood on the tree already (Dovber Levin). About a hundred fathers, then about 190 more spelled one way on the map and another in the article, joined. Before adding a father by name, look him up (`tools/w.py`).
- **The build itself** joined two couples of one name (Mendel and Mushka Shemtov: née Goldman of Montevideo, née Palace of Crown Heights). keep2.py now looks at her own family's name, from the map's cards or her father's; "not one couple" in k.log is what it kept apart.

## The families that weren't connected
Tzfasman, Palace, Newman and Browd are in, from the obituaries and the l'chaims. Attal: no source says who is whose brother. "Lazell": nobody found.

## Lines in k.log that do nothing (`!!`), and are fine
About 14: three of d8be3be081 (Azimov/Posner), "has one" where the father told is the one who's there, Bichovsky, Blank (4060836, tied another way).

`lost-2cd6e29b.txt` is the comparison from before the repair.
