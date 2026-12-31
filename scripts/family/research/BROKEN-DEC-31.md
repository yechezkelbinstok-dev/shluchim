# What the last pass broke on the family tree (Dec 31, 2026): start here

The owner asked for the full extent to be found: "it could be a good much further than that, who knows". This is what was found, not all there is. Nothing below is fixed. Live commit: 2cd6e29b. Before the pass: 8a60643c. Before everybody on the map was put on: 88964ab9.

## What the pass did
`fixes.txt`: blocks twice-10 (couples who stood twice), twice-11 (lone listings joined), part-3 (namesakes parted), corsica, gurkow-boston. Also teshuros.py (`part` list, labels for listings already parted), keep2.py (parted people aren't joined to a l'chaim), lchaim.py + lchaim-fathers.txt (`not:`), spell.py (Miller), doubles.py + check.py, and data/fathers.json, data/maiden-names.json (the map's cards).

## Surely wrong
- Sarah Herson, wife of Asher Herson (118912, 120058, 405402, 828109, 117659): lost her parents Avrohom and Bluma Osdoba. Cause not found; nothing by that name is in fixes.txt.
- Menucha Blank (4060836): lost her parents Yehuda and Miriam Chaya Ferris (117543), who fell out of the main family. Likely cause: the line `[a:יהודה יצחק פריס>k:מנוחה>w:מענדל בלנק] isx [m:4060836|Menachem Blank]` now says "nobody" in k.log.
- Yosef Y. Okunov (117671) and Chani: he lost his parents Mayer and Rochel Okunov, and she fell out with him. Cause not found.

## Looks wrong, cause not found
- Yossef Lewin: 8 children, now none by that name. He stands twice (4669173 + Bracha nee Teichtal bas Chaim Menachem; and Yosef Yitzchok Lewin + Bracha nee Teichtal, 8 children). Probably one couple.
- Yisroel Meir and Baila Rodal (117862, Milan): their one child is gone from under them. Look at the `isx` line on Mushka and Yisroel Silverstein.
- Gittel Leah Stolik: lost her parents Tzvi Hirsh and Rivka Spritzer.
- Mendel Sudak (634165), on the map: father was Nachman Sudak (117824), now Sholem Ber Sudak, with his own center as his parents' house. Not touched by hand; it came with the map rebuild.
- Levi Pinson (3409050): marked `away` on the map since he got a father. Check it's right.
- Dov and Shterna Gruzman 11 to 10 children, Boruch Tzadok Posner 5 to 4: maybe a child who stood twice, not checked.

## Lines in k.log that did nothing (`!!`)
- part-3: `[a:מנחם מענדל אשכנזי (באר אורה)>w:רחל אשכנזי] is ash_bo_w` (nobody); `[a:שמואל פרלשטיין] part 3588518 =per_ga` and `[a:מנחם מענדל כהן (ביתר)] part 445198 =coh_ma` (no such listing). As a result the Cohens of Marseille (445198) aren't tied as husband and wife.
- doubles: Bichovsky `isx`; d8be3be081: Azimov/Posner, three lines (this may be the Posner child).

## Lost on purpose (parents, wife or children that were another's, or without a source)
Cohen of Marseille, Segal of Katamon (118257), Perlstein (3588518), Naparstek (5837382, nee Schapiro), Ashkenazi of Be'er Ora (5271713), Gabay (118158), Levitin (1574082), Gurkow of Stoughton (117632), Goldman of Cape Town (222957), Raskin of Huntington (2613667), Mendel/Mendi Cohen (308001, 421156, 760436). Worth a second look all the same.

## Lost earlier, before this pass, and not looked into
Dubov (Blumi, 117597), Rubashkin (Esther, 117899), Michaan (5973774): bas Sholom Rosenfeld. Hecht (118047) bas Posner. Mussie Deren (2901465) and Mushky Shmotkin (5678758). Mayzlesh (6342563), Laufer (6368968), Korf (5105695), Grunblatt (2407885, 3467276). Some were left without parents knowingly (two fathers in one town: WHERE-IT-STOPPED.md).

## Not connected, and never were
Since everybody on the map was put on (e3a52790), 5,977 of the 11,468 people listed there stand outside the main family (596 before): their parents aren't known. 5,018 couples from the l'chaims were left off as well ("neither on the tree" in lchaim.py), which would tie many of them.
- **Tzfasman**, sourced but NOT entered. COLlive, https://collive.com/noti-tzfasman-36-obm : Chaim Ezra and Dina Parel, parents of the late Noti (Nosson Note), Shternie Levy (Cincinnati), Moshe, Zalman (Brazil, 7276890), Levi (Canarsie, 2760734), Chani Lieblich, one more in LA (likely Mendy), Shmulie, Boruch, Mushki Sapo[chkinsky], Nechama, Rivka. https://collive.com/mrs-bluma-tzfasman-90-obm : Bluma, wife of Moshe Meshel, mother of Chaim Ezra, Gisi Wilimovsky, Paya Gelbshtein, Rochke Yeret. Chabadpedia: Chaim Ezra is Yaakov Gansburg's son-in-law; Bluma is bas Chaim Ezra Bronstein. Also the late Yisroel Noach (crownheights.info/crown-heights-news/13528; "Reb Chaim Tzfasman", so likely the same family). Spouses in mazal.json and lchaims.json: Moshe + Chani Wenger (on the tree as Chana "Tzaftman"), Levi + Faigy Gluckowsky, Mendy + Mimi Simpson, Shmuly + Dina Perl, Chani + Moshe Lieblich, Mushky + Mendy Sapochkinsky; COLlive's lists: Berry (likely Boruch) + Raizy Kahanov bas Dovid, Nechama + Leibel Bernstein ben Shmuel of Toronto. צפתמן comes out "Tzaftman": it should be Tzfasman. Not known how Menachem and Myriam of Spring Valley (6656482) belong.
- **Attal**: 24 people, none in the main family. **Palace**: Menachem and Shmuel Meir have no parents. **Newman**: Yitzchok (117552) has no parents (his wife Amina is bas Dov Yehuda Schochet, that's right); Dov and Geula nee Cunin (118542) stand alone. **"Lazell"** (the owner's word, maybe dictation): nobody found. **Shraga Feivel Browd** (Crown Heights): the owner sent a screenshot of him; not looked into.

## Finding the full extent
1. `lost-2cd6e29b.txt` (here): everything the comparison printed, with the names gone from the tree (none of them checked one by one) and what was lost between 88964ab9 and 8a60643c.
2. `tools/compare.py OLD NEW` and `tools/compare_listed.py OLD`: the same after any build. The first skips every name that stands more than once, so namesakes still need a check of their own.
3. The joins themselves (`is`, `isx` in twice-10 and twice-11) were judged partly on name and place: go over them for two people made into one.
4. `doubles.py`: 19 couples who may stand twice, none written into doubles.txt yet.
5. There is no automatic test of the tree or the map; `npm test` doesn't exist. After a build look at the opening page: Yechezkel Binstok with his parents, brothers and sisters.
