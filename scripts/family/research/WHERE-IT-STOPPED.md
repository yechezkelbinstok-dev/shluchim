# Family tree: where the work stopped (Dec 31, 2026)

## Editing on the tree itself: where it stands (Dec 31, last thing done)

- Live: Edit on anybody (web/family.html, web/tree-edit.js): add, change, connect two who are here, make two one (which is right, who else stands twice), unlink, remove, undo. "All N descendants" opens every branch (drawFull/scene).
- His changes go to `web/data/tree-edits.json` once his GitHub key is on his device (Edit > Save to the site); till then only on the device. Built in by teshuros.py `edits()`; export.py writes tree-ways.json and family.json's `v`, `e`.
- Going over them: `python3 scripts/family/edits.py` (ok, fix; see its top). It hasn't been run on real changes yet.
- Not checked: the newest changes (connect, "one person") through the full build; they passed on the page. The first editor's 12 test changes matched the build. After the next `run.sh`, compare.
- Geni: owed to him: computer steps: geni.com/platform/developer > Applications > make an app; then request_credential for www.geni.com. Never paste the key in chat.

**What the pass of Dec 31 broke is put right: `BROKEN-DEC-31.md` says what kinds of mistake it was.**

## State (Dec 31, late)

About 39,400 people, live. The relation finder has "Closest", "By blood" and "More ways" (family.html, `&way=blood` / `&way=N`).

**How right is it?** `python3 -s scripts/family/audit.py posts`: 783 couples whose l'chaim names the fathers, against the parents on the tree: about 5 wrong, so about 99%. That measures the couples with a post, not the oldest generations.

### Checks (run after any change; they change nothing)
- `../audit.py` (kids, pairs, nee, posts): one child twice under his father, brothers whose wives are one woman, a wife with another couple's parents, the posts. Most of what "kids" and "pairs" print is two people: read the father's article.
- `../doubles.py` and `../check.py` print at the end of `run.sh`; the first line should read `{'age of parent': 12, 'lifetime': 1}`.
- `tools/cmp/full.py OLD NEW` and `tools/gone.py OLD NEW cmp/c.js`: who an earlier build had and this one hasn't.
- `tools/tests/*.mjs`: the page itself, English and Hebrew, phone and computer.
- After a change to `data/*.json` of the map: `npm run build`, then all of `run.sh fast` (not `bld.sh`, which starts later).

### One or two, no source says (left apart)
Names, not numbers, since those change at every build. Yechezkel (Leib) Klein; Ron Mizrahi; Avi Weinstein; Gershon Sandler; Yona Greenwald; Ari Schwartz; Devorah Hershkop née Kurant; Yitzchok (Aharon) and Chana Mann of Oak Park; Namdar; Dovid Chen; Gurevich; Avrohom Kurant; Yossi Simon; Eliezer Gansburg; Yossi Avtzon; Munitz/Mintz; Chaim Dovid Laine; Yisroel Yosef Schneerson; Yosef Mochkin; Michaelashvili; Schechter; Kotlyar of Oryol; Yifrach; Pil; Touger; Dubinsky; Chanowitz; Yechezkel Deren; Weber; Blank; Wolowik; Engel; Stambler; Gruzman; Hazan; Gellis; Bronstein; Wolff; Kahn of Moscow; Mendelzon; Yechiel Goldberg of Toronto and Meir Yechiel Yehuda Goldberg (both née Eisenbach); Mendel Bell and Menachem Mendel "Baal"; the Cohen brothers of Kazakhstan, each with a wife Leah Chana Perl; Chana Sheina Gurevitch, wife of both Sholom (Lyon) and Schneur Zalman.
**Read and not the same:** Kugel née Rosenfeld and née Dubrawsky, Krishevsky, Elbaz, Shmuli Brown, Lefkowitz, Stillerman of Islip, Tzikvashvili, Elishevitz, Sabbach, Mochkin, Lasker, Kramer of Merrick, Zajac of Rock Hill, Marozov, Moshe Adler, Mazouz, Ruderman, Volovik of Lenox and of Queens, Krinsky of Libertyville, Ceitlin of Bozeman, Mendy Dalfin's two, Weingarten, Elad Cohen, Gerlitzky of Tel Aviv, Groner, Gottlib, Klein of Lauderhill, Hecht of Cortland, Klyne, Gabay of Rechovot, Wagner Menachem and Mendy, Ginsburg Dovi and David, Lider, Naeh, Butman, Horenstein, Madar's two sons-in-law Mizrahi, Davidson's two Cohens, Bloy's/Yuval's two sisters.

### Without parents still, or not all told
Esther Rubashkin, Blumi Dubov and Devorah Leah Michaan (née Rosenfeld), Mussie Deren née Shmotkin, Mushky Shmotkin née Stern, Rivkah Mayzlesh née Gurary, Shmuli Laufer, Mushky Glitsenstein of Royal Oak (a granddaughter of Berel and Bat-Sheva Shemtov, née Shemtov or a daughter's daughter), Motty Harlig (Las Vegas, wife Esty Gajer 2020: not Shea's Motti), Arele Matusof of Delray Beach, Miriam Rosenblum née Palace. Matusof of Calgary: a ninth child, a boy born about 2009, name not found. Yosef Levin of Palo Alto: 13 children, 9 here.

Read this first, then the family section of `HANDOFF.md`. The work goes on: the owner wants everything here done, without holding back to save credits.

## Start here

He wants all of it done without being asked again ("Do everything"). The order:

1. **The rest of COLlive's mazal tov lists** (fathers: "ben R'", "bas R'"). Read: pages 2-26, about 70 of 27-510, nearly all of 511-787. Still to read, about 430: most of 27-510, 653-660, 556, 677, 680-683, 687, 690, 695, 698, 702, 706, 775, 788, 789 (`https://collive.com/mazel-tov/page/N/`; the numbers drift as new posts come). One page at a time: five at once got 429. Firecrawl batch with concurrency 1, about 5 seconds a page. `tools/join.py` puts what's read into one file {"collive/N": markdown}, `python3 -I scripts/family/mazal.py FILE` adds it to `data/mazal.json` (what's there stays), then `run.sh`. The raw pages stay out of the repo.
2. **Yizkor.** `yizkor.csv`: the 1,113 notices of 5779-5786, with links. "to read": 232 whose person is on the tree, to be read for the exact date, the spouse and all the children (read by Firecrawl, not gone through yet: job_a517442ee52236ab5482651c, kept till Jan 1, 17:00 UTC; else read again, one at a time). 92 dates are in already (`teshuros.txt`, keys yiz-…; `tools/sure.txt`). "unsure": who it is isn't settled. On the tree for sure, the exact date still to be read: Moshe Yitzchok Gurkov (son of Yaakov Yosef Gurkov); Shaindel Zelda Levitin (daughter of Nissan Pilchik); Levi Wolosow (son of Chaim Wolosow); Sarah Landes (with Yehuda Landes); Rochel Beila Lipsker (daughter of Schneur Zalman Duchman); Ruth Averbuch (daughter of Dov Yehuda Schochet); Pesia Nechama Levertov (daughter of Chaim Schneur Zalman Prus); Rochel Kaplan (daughter of Peretz Hecht); Devorah Greenberg (daughter of Aharon Hazan); Etel Nechama Bryski (daughter of Yisroel Yosef Eckhaus); Sima Karp (daughter of Mordechai Rivkin); Malka Raizel Rosenfeld (daughter of Mordechai Dovber Lokshin); Sarah Soroka (daughter of Menachem Mendel Brook); Leah Ginsburg (with Moshe Yosef Ginsburg); Menachem Mendel Okunov (son of Dovid Okunov); Henya Malka Zalmanov (daughter of Fishel Barak); Chana Zhitlani (daughter of Gershon Elisha Schochet); Esther Reinitz (with Chaim Shlomo Reinitz); Rivka Chefer (daughter of Chaim Yosef Rosenblum); Miriam Slavin (with Tzvi Slavin); Shifra Stone (daughter of Eliyahu Machlis); Tzvi Thaler (with Rochel Bluma Thaler); Miriam Diskind (daughter of Yosef Aryeh Feller); Sarah Teitlebaum (daughter of Binyomin); Yitzchok Lebovics (with Chaya Aydel Lebovics); Dovi Ruchamkin (son of Avrohom Ruchamkin); Golda Aronov (daughter of Chaim Minkowitz); Chana Freida Arnold (with Yitzchok Arnold); Miriam Bentolila (daughter of Yeshua Hadad); Refoel Zamir (with Rochel Zamir); Leah Rivka Greenberg (with Yosef Greenberg); Vika Thaler (with Yitzchok Thaler); Devorah Frumer (with Shmuel Frumer); Beila Schwei (daughter of Nochum Wolf); Roza Kosofsky (with Yitzchok Kosofsky); Chana Etka Feldman (daughter of Yaakov Chaim Rosenblum); Shmuel Greenfeld (with Kreina Devorah Greenfeld); Sima Paltiel (daughter of Isser Kluvgant); Feiga Kornblit (daughter of Aharon Felberman); Shlomo Freundlich (son of Yoel Freundlich); Chaya Mochkin (daughter of Zalman Leib Estulin); Golda Miriam Shifrin (daughter of Chananya Heller); Sholom Gurewicz (son of Shmuel Gurewicz); Rivka Karp (daughter of Zev Avrohom Slavin); Talma Levy (with Dovber Levy); Chaim Moshe Goldshmid (son of Sholom Ber Goldshmid); Peretz Laine (son of Eliezer Laine). Liba Breina Schtroks and Luba Schtroks of Cologne are one. 5779's page is laid out otherwise (https://collive.com/yizkor-the-souls-we-lost-in-5779).
3. **Geni.** He wants it connected and asked again on Dec 31. The app form's Submit did nothing on his phone, so give him the steps for a computer, short, one by one. Its terms bar bulk use: for checking and filling by hand.
4. `python3 scripts/family/write.py --write`: fathers and maiden names found since go to the map's cards (Hebrew too). Not run since the mazal tov lists came in.
5. "Mistakes still to fix", "Ancestry still to add" below, and:
   - "Rivka Cohen", wife of Mendel Cohen of Salford (308001/421156), of Menachem Mendel Cohen of Be'er Sheva (118035) and of Mendi Cohen of Tel Aviv (760436), is three women: `part`.
   - Not the same man, though the name is: Mendel Slonim ben Aaron of Binghamton, Mendel Kaplan ben Levi, Yankele Raskin ben Yeruchim (OTHER FATHER in lc.log).
   - Rosenfeld of Zurich, Hazan of Rome, Weiss of Charlotte, Greenberg of Cleveland, Shmotkin of Milwaukee: two fathers in one town, so their children stand without parents till a post names the father. Shmuel Posner's daughter Chaya Hecht too.
   - Zhurba: Avraham as Mendel's father rests on his being the one Zhurba found in Montreal's community; the owner hasn't confirmed it. A Mushka Zhurba (Beth Rivkah Montreal) is likely Mendel's sister: not on the tree.
   - Chaya Mushka Mayzlesh (Mendel Wolowik, 2017), Blumi Alpern; name likeness only: Yankel Wilansky, Pushnitz, Braverman, Shuchat.
6. **The map** (tasks from before): postings (drop "since" where a year in Merkos's list is no later than the start of an earlier posting: Krichevsky London, Edelkopf Podgorica, Perman San Bernardino, Deren Stamford, Oirechman Buenos Aires, Begun S. Paulo, Leibel Shuchat, Mondshine Moscow); a flagship star for one-house shetachim; flagships of sub-shetachim; the top bar and settings menu (he disliked the floating header: "scared you might screw things up"); start years for 158 undated houses.

**No made-up rules.** Women, children and drawings are in with the photos (Dec 31), everybody on the map is on the tree whether his family is known or not, and nobody is kept off for his age. None of those rules was the owner's. Before writing "left out" anywhere, ask whether he said it.

`tools/`: push.sh (commits, pushes both branches), bld.sh (rebuilds from fixtree on, 85 s), dry.sh + mk.py (tries a file of facts), w.py (`w.py 'word word' '#num'`), f1.py (fathers on the tree against the posts), lost.py + o2n.py (who an earlier build had and this one hasn't), dbg2.py; `tools/tests/`: the browser tests (the server on 127.0.0.1:8765; scroll2.mjs drags a finger down both lists). They name the old scratch folder: set `S` to yours.

## What the owner asked for, and where each stands

| | |
|---|---|
| Proper profiles, not just name and years | Done |
| Berel Mochkin and every head shliach linked | Done |
| Teshuros dug through properly, for the tree | About 230 gone through and entered (three batches, Dec 31); the few left are under Teshuros |
| Mistakes in the tree: people doubled, couples not joined, wrong years | **Mostly done; list below** |
| Ancestry covered better (the Shpoler Zeide was only an example) | Partly: `einikel.txt` has whom 80 families are told to come from. The profile's "Descends from" shows only those reached by an unbroken line on the tree; the rest is in the data (`zx` in web/data/people) and not shown (owner: "kinda dumb if there's no actual continuous link") |
| Owner's additions (Hertzel, Groner, Okunov, Brashevitzky) | Done |
| Live site | Up to date (Dec 31). The owner, Dec 31: "you have 100% permission always to push to main live Branch": test, then push to `claude/bold-albattani-aqfnj9` without asking |

## How to go on

- Needs the private repo `chabadpedia` beside this one (`/home/user/chabadpedia`). `sh scripts/family/run.sh` rebuilds everything in about two minutes.
- New facts and corrections: add lines to `scripts/family/teshuros.txt` or `fixes.txt` (people are named in them by article or by listing, not by number; the notation is at the top of `teshuros.py`). Look a person up under several spellings before adding him.
  Easier: write the lines in a file of your own with the numbers people have in the tree as built (`#3648`), and run `python3 -s teshuros.py add FILE`: it turns the numbers into names and adds the lines to `teshuros.txt`.
- `#N` below, in `facts/` and in `pairs.*` is a place in the list `p` of `git show 9418d1b3:web/data/family.json`.
- `facts/` and `tools/tw.py` are how the two files were written, with numbers for people. The tools expect the old folder (`/tmp/claude-0/s/483723518809/scratchpad`) and working copies that aren't in the repo, so they're for reference. Don't rerun `tw.py` over the two files unless that folder has been set up again.
- `teshuros.csv` is every teshura found, by key, with its link. Texts: `curl` the PDF, `pdftotext -layout`.
- `candidates.csv` is 245 pairs that look like one person standing twice, both told with the same town or post. All read on Dec 31 against the articles of the father and of the father-in-law: about 125 joined, the rest are cousins of one name and stay apart.

## Related to himself (web/family.html, asked by the owner Dec 31)

"Add where you can see how someone is related to themselves, since there's a lot of intermarriage in Chabad." `?p=X&to=X`, or Related to > Himself. `selfRed`: his father and mother by blood, then his wife and he by blood (also a row on his profile, "Related to himself"). `rings`: any other ring that comes back to him, no household twice on it. `ring` draws the first two closed, the forebears on top. 370 people whose parents are of one family, 398 married into their own. Check: `tools/tests/self.mjs LANG W H`, with the unlock code in UNLOCK (never written in the file).

## Rules that cost the most to learn

- No sentences taken from Chabadpedia. Every line on a profile is in wording set once, the way a Lubavitcher says it: "770", "Kvutzah at 770", "talmidim hashluchim", "learned", never a nameless "Kollel". What doesn't fit the set wording gets a wording of its own (`say.py`), it isn't dropped.
- A fact found only on Chabadpedia is low confidence. Its text isn't copied into this public repo.
- teshura.com's robots.txt disallows everything, so it isn't crawled: 632 of the 984 teshuros Chabadpedia cites are there. Its owners' permission would open it.
- Geni: a key is free, but its terms bar competing apps, showing other users' data to third parties and taking more than needed. Good for checking older generations by hand, not for bringing in bulk.

## Teshuros

All of `teshuros.csv` that could be downloaded has been gone through, and the chabad.info ones found on Dec 31 (keys beginning `n`) too; what they tell of families is in `teshuros.txt`, under each one's key.

**Left:** the English 89af3431fc (Majeski) only in part. Everything else was read and entered.
- 403 to curl: Sochaik–Cohen (chabad.info post 711118), Azdaba–Friedman (711403). Scans with no text: n72a3bdcfa (Gerlitzky–Popper, 12 Sivan 5781), n6486268ce, n77d0fd7f8 (Moscowitz–Gordon, 20 Kislev 5773), nc2c91e997.
- Paltiel, "Achim Chassidim", 2 Nissan 5770: the link is in Chabadpedia's article on Dovber Paltiel.

**Nothing on family in:** 1603738e11, 159428b422, 2c67235e7c, 5a3839729a, 35180e5b2a, c0aca172f1, eceb5afa35, eccb61b11a, 0fbd05811f, 5020087d88, 5bb17ad70e, 3cd0c9dc8e, ca7467c460, f9b40e803c, 89a6e941bd, 0da3c216f8, 327aa9ae46, 2382255b6f, 750e07d3d0, 9440de7629, c1c090eaa6. d38ac2da76 = d8be3be081; 5368d6de03 = Piekarski, entered.

### Not settled, so not on the tree

- 171d840587: chosson Mordechai Shmuel Axelrod, kallah Chana Rivka Goldberg, a granddaughter of Daniel Dov Goldberg, her brother Simcha Bunim: whose children.
- 330b0e9af6: chosson Menachem Mendel Halperin, a son of Yitzchok Meir or of Moshe Tzvi Heilprin.
- 385036b67c (Greenberg and Segal), 83facc86a4 (Kramer), 02a3807397 (Kesselman), ee1ba0e8b6 (Lubecki): the parents aren't told.
- bec0a3d4f2: father of Moshe Aharon Baitch, b. 1 Rosh Hashana 5772. a81ee4ee1a: Menucha Rochel Blank's line to Avrohom Leib Lev.
- Parents of Rivka Matil Wolf née Cohen and of Levi Telsner's wife; Zajac's wife Esther Miriam; two fathers told for Leah Gutnick; the mother née Zwiebel in Labkowski and Ester.
- Shmukler (#2594 of build 9418d1b3): wife Tcherna, d. 1 Cheshvan 5767, or Frumet Nechama. Kubitshek's children: Keila Rus Chedva's or Menucha's.
- n829d2420f: chosson Sholom Dovber Liberow is a grandson of Chaim Shmuel Menachem Mendel Liberow; which son is his father isn't told.
- n786342eb8: Meizlish, "ben achar ben" from R' Moshe Meizlish of Vilna, the ninth generation; the names between aren't told.
- Couples nobody on the tree is told to be related to (Azagui and Musik, Glass and Pasternak, Maimoni and Chelek, Kunin and Hertz, Bogler and Elituv and others) were left out; they're in the texts.

### d8be3be081 (Beis Rabbi, ch. 24)

Entered, but for this, where it says otherwise than the tree: there Chaya Dabba is the wife of Boruch Shmuel, and Levi Yitzchok (father of Shmaryahu and Schneur Tzvi Hirsh) his son; the tree has her as Chaim Avrohom's wife, and that Levi Yitzchok under Boruch.

## Ancestry still to add

- The Shpoler Zeide isn't on the tree. Chabadpedia: הסבא משפולי (two of that name, cousins); descendants named under Geisinsky (Moshe Aharon, Sholom Dovid), Pesach Moshe Zeide, Yom Tov Ehrlich, Horenstein (#2654), and #2057.
- Not on it: the Baal Shem Tov (Berel Slobodyansky #3472 is told as a descendant), R' Elimelech of Lizhensk (brother of R' Zusha, who is on), the Apter Rov, the Kozhnitzer Maggid, the Chozeh of Lublin, R' Menachem Nochum of Chernobyl, R' Leib Sarah's (Yaakov Mordechai Twerg #25356 is told as a grandson), the Levush, the Panim Meiros (Kletzker #3580: his father Moshe Eisenstadt #22149, son of Michoel, son of Meir), the Tosfos Yom Tov (Pinsker, Tumarkin).
- On it already, with descendants to compare: the Maggid #110, Avrohom HaMalach #684, Aharon of Karlin #660, Asher of Stolin #885, Chernobyl #1603 and #1114, Cherkas #3045, Hornosteipel #1291, Ruzhin #2536 (mother Chava, daughter of Malka, daughter of R' Menachem Nochum of Chernobyl), the Chasam Sofer #1690, R' Levi Yitzchok of Berditchev (daughter Liba Tirtza, wife of Aharon Walless; Yosef Simcha Bunim; Yekusiel Zalman).
- Chasam Sofer's children: Ksav Sofer #12677 (sons Simcha Bunim, father of Akiva; Shimon of Erlau #12678), Shimon of Cracow (son-in-law Akiva Kornitzer #2238), Yozef Yuspa (son-in-law Yehuda Grunwald); sons-in-law Dovid Tzvi Ehrenfeld #12680, Eliyahu Kornitzer then Shlomo Zalman Spitzer (Gittel), Moshe Tuvia Lehman (Simcha).

## The Rebbe ben achar ben to Dovid HaMelech

Asked by the owner. Told, but not proven, and no list of names: R' Yeshaya Horowitz of Tzfas (Eden Tzion, p. 161) in his father's name, that R' Noach Altschuler, the Tzemach Tzedek's grandfather, was from the stock of R' Yechiel Hillel Altschuler, author of the Metzudos, who's told as from Dovid HaMelech. R' Yehoshua Mondshine and others question it: the author of the Metzudos was still alive in 5553, when the Tzemach Tzedek was a child. (Chabadpedia: יחיאל הלל אלטשולר, מלך מבית דוד.) So it isn't on the tree. The line through the Alter Rebbe and the Maharal is.

## Done Dec 31: kinds of mistake found, and how to look for more

- One man standing twice (a son under his father; the same man under his father-in-law): 28 men joined where the name and town are the same, nobody else on the tree fits and the two fathers are of one generation. About 55 more pairs share a name and a town but somebody else could be meant: left apart.
- One woman twice (a daughter under her father; a wife with no parents): 3 joined, about 25 likely ones left apart (Leah Wolf née Refson, Chani Drizin née Schlanger, Devorah Hershkop née Kurant...).
- One child listed twice under his father, by a nickname and by his name (Heshy and Tzvi Hirsh, Itchel and Yitzchok): 8 joined.
- Parents guessed by the family name and hometown of a l'chaim (`lchaim.py`) can be the wrong house of that name: Mushky Schwei née Gurary of Buffalo is Avremel's daughter, not Menachem's. COLlive's Mazel Tov pages (collive.com/mazel-tov/page/N/, 786 of them) name the fathers: "ben R' Shuey".
- One woman as two wives of her husband: 11 joined. Four men who were two people of one name parted (Levi Yitzchok Matusof, Azriel Zelig Volpo, Schneur Zalman Kenig, Boruch Kaplan).
- Wives whose fathers are named in their husbands' articles ("בת ר' ..."): about 90 entered, each read against its sentence. Where a man married twice, look which wife the sentence is about.
- Still two wives and not settled: Yitzchok Sandroy (Sagiv Amit's daughter?), Avrohom Yitzchak Rabinowitz of Mevaseret Zion (Chana Miriam, on the map Odelia), Moshe Shmuel Oirechman (Nava Pnina, on the map Faiga), Dovid Feldman (Chaya Rivka, on the map Chana), Sholom Bruchstat, Shmuel Perlstein, Nechemia Vogel, Shabsi Alpern (Esther, on the map Yael), Yaakov Stambler.
- A fresh sample of 60 (seed 3141): 55 read against their articles, 5 known only from l'chaims or teshuros and not read again: no wrong fact, one gap (a wife's parents told in the article and not on the tree; since entered).

## Mistakes still to fix

**One person or two, not settled (a name, and whose son or son-in-law):** Schneur Zalman Ehrentreu of Yerushalayim (son of Elazar; son-in-law of Chaim Avrohom Belinitzky), Menachem Mendel Weiss of Crown Heights (son of Moshe Yosef; son-in-law of Dovid Junik), Sholom Dovber Chazan (son of Avrohom; son-in-law of Bentzion Stock), Sholom Burgen (son of Yehonatan; son-in-law of Gershon Tzvi Friedman), Menachem Mendel Labkowski (son of Schneur Zalman; son-in-law of Moshe Naftalin), Devorah Hershkop née Kurant and Devorah Raizel wife of Moshe Noach, Efraim Okunov (son of Mayer; son-in-law of Sholom Dovber Mochkin), Yehoshua Zelig Gopin (son of Boruch; father-in-law of Asher Pizem), Shmuel and Shmuel Reuven Shuchat (sons of Leibel; one or two). Mushka, daughter of Shachar Shaer, isn't the wife of Shneur Cohen of Rosh HaAyin.

**To check:**
- Yisroel Halperin of Herzliya #3082: his article says he had no children, Ephraim Dagan's says Leah Dagan #8161 is his daughter.
- Wives named otherwise on the map: #451 Tal, #2107 Kamenitzky, #4357 Kastel, #3639 Segal.
- A year of passing or a son's year of birth stored as his own birth: Aharon Leibov 5672, Eliezer Cunin #12014 5664; Avrohom Baranetzky b. 5692.
- Chanchie Shemtov #10131 is listed as "Shayna Shemtov".
- The last build (32,266 people) wasn't gone over with `tools/ages.py`, nor looked at person by person.

**In the code:**
- `export.py`: a maiden name should take her father's English spelling when the Hebrew is the same (85 people: Fisher/Fischer, Marozov/Morosov, Edelman/Eidelman, Wolf/Wolff…).
- `check.py`: bring in the checks of `tools/audit.py` and `tools/ages.py`.
- `towns.txt`, Hebrew missing: Tcherny-Ostrah, Chaussy, Yegoryevsk, Tchernigov, Erlau, Kimpolung, Rishon Lezion, Lantzut, Grodzisk, Dovrat, Berezin, Olgopol.
- Names misread by the parser, to put right by hand: "Avrohom Nhrg Bichd", "נוספת ששמה לא ידוע לנו", "Ohinda" (ראובן ופריידא חייקין, בנימין ובריינדל וולף, ברוך וריבה שור), "מזידיטשוב רבי נתן אייכנשטיין", "כמשנה חנה חדד", "אלחנן צייגר לוד אחיסמך", "עודד כי טוב", #9879 (Moshe Alexandrov, son of #1079, father of #1048), #204, #61, #25219, #30651, #30893, #3464. About 450 people have one name only and 1,677, nearly all women, none.
- Heads not joined to a family (60): Chaim Shmukler, Areyah Kaltmann, Kuti Alperowitz, Asher Bronstein, Manis Barash, Baruch Myers, Meir Kozlovsky, Ari Laine, Sholom Dubov, Levi Jaffe, Mendel Polichenco, Shalom White, Mordechai Einbinder, Shaya Deitsch, Yosef Biston, Yakov Fellig and others.

**Told in Chabadpedia articles, not entered yet:** the families of Binyomin Kletzker #3580, Eliezer Barkahn of Polotzk, Yehuda Leib Pinsker, Moshe Tzvi Naeh, Mordechai Ziskind Landa, Telushkin #2273, Sharfstein #860, Metzger #1251, the Tumarkins of Homel (article on Epstein #3381), Shimon Moshe Diskin #3752, Yocheved Schneerson #2623 (Sheinberg), Scheiman Itkin #4261, Menachem Mendel Zuber #1746, Boruch Chaimson (son of #4597), Einav Vaspi #2226, R' Zusha's circle #351, Mordechai Groner #1507, Yaakov Schneerson #2510, Dovid Okunov #545, Yosef Vigan #2448, Bentzion Schneerson (husband of #204). Wives without a name: #23736, #25137, #25788, #690's second. The boxes' `children` fields (1,387 English, 147 Hebrew) aren't compared yet.

## At the end

`sh scripts/family/run.sh`, look at the page on a phone and a computer, bring `HANDOFF.md` up to date, push, then ask the owner's OK for the live branch.
