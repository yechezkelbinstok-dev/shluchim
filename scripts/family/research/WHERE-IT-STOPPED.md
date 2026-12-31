# Family tree: where the work stopped (Dec 31, 2026)

Read this first, then the family section of `HANDOFF.md`. The owner stopped the work here to save credits; it isn't finished.

## What the owner asked for, and where each stands

| | |
|---|---|
| Proper profiles, not just name and years | Done |
| Berel Mochkin and every head shliach linked | Done |
| Teshuros dug through properly, for the tree | **Not finished: 15 entered in full, about 35 good ones still to read** |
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
- `candidates.csv` is 245 pairs that look like one person standing twice, both told with the same town or post. **Not read yet**; many are right, cousins of one name are the danger.

## Rules that cost the most to learn

- No sentences taken from Chabadpedia. Every line on a profile is in wording set once, the way a Lubavitcher says it: "770", "Kvutzah at 770", "talmidim hashluchim", "learned", never a nameless "Kollel". What doesn't fit is left out.
- A fact found only on Chabadpedia is low confidence. Its text isn't copied into this public repo.
- teshura.com's robots.txt disallows everything, so it isn't crawled: 632 of the 984 teshuros Chabadpedia cites are there. Its owners' permission would open it.
- Geni: a key is free, but its terms bar competing apps, showing other users' data to third parties and taking more than needed. Good for checking older generations by hand, not for bringing in bulk.

## Teshuros

The front pages of all 198 that could be downloaded were gone through. **Entered in full (15):** Pewzner and Feldman–Mondshine; Sudakevitch–Raskin; Klein, Lipskier, Denburg–Levy; Tennenhaus, The Atvotzkers; Gurkov–Gutnick, Levy–Fischer, the Jewish Standard on Mendy Gurkov; Eidelman, Edelman–Polter, Piekarski–Samuels, Rodal–Amar; the Klimovitch one (98452331fb); Deitsch–Feiglin.

**Next, to read in full, best first:** 727788b1be, a0d6b5209d, ec005df763, 171d840587, a9cede5640, 330b0e9af6, 2b39d34595, a6528666ad, cef1696d44, aa1270c9f8, 6b262fc99c, 4a9a848775, f94972d998, 06aa74af15, a81ee4ee1a, c8621dcb73, 8196e2b995, 55ef5e66b4, 2860a4f6cf, fb8fe61ebb, 863bfdcd6a, 5341a3fb42, 455fa9f0aa, c30a665708, f9bf0e095b, 50b4f4f700, bec0a3d4f2, 25d64bee1d, 6123f68bb9, 0b6c3982c3, 1d6b612dbc, cdaafffba6, 83facc86a4, 89af3431fc, 02a3807397, f99b582d13. Not in the csv:
- Vishetzky–Raskin 5783: https://col.org.il/files/uploads/original/2023/08/64eb515760546_1693143383.pdf
- Axelrod–Goldberg, Elul 5784 (likely the same as 171d840587): https://col.org.il/files/uploads/original/2024/09/66ec87e0174ad_1726777312.pdf
- Pevzner–Belinov, Teves 5782: on chabadpedia.co.il, `תשורה_פבזנר_בלינוב.pdf`
- Paltiel, "Achim Chassidim", 2 Nissan 5770: the link is in Chabadpedia's article on Dovber Paltiel

**Nothing on family in:** 1603738e11, 159428b422, 2c67235e7c, 5a3839729a, 35180e5b2a, c0aca172f1, eceb5afa35, eccb61b11a, 0fbd05811f, 5020087d88, 5bb17ad70e, 3cd0c9dc8e, ca7467c460, f9b40e803c, 89a6e941bd, 0da3c216f8, 327aa9ae46, 2382255b6f, 750e07d3d0, 9440de7629, c1c090eaa6. d38ac2da76 = d8be3be081; 5368d6de03 = Piekarski, entered.

### Couples told on the front pages, not entered yet

- cef1696d44: Sholom Dovber Wolf and Chaya Mushka; grandparents Efraim Wolf and Pesia née Paris (her mother Beila Paris, Petach Tikva).
- a6528666ad: Chaskind; chosson son of Shlomo and Leah, grandson of Sholom and Marisha Chaskind and of Chanoch Henoch and Chana Rapoport (brother Avrohom, London); kallah granddaughter of Schneur Zalman Butman and Avrohom Yeshayahu Sverdlov.
- c8621dcb73: Chanan Labkovsky, his mother a daughter of Sholom Dovber Gurary (son of Moshe Gurary, son-in-law of Yirmiya Aloy); Eidel Dina, granddaughter of Elimelech Zweibel. (Sara Labkowski née Belinow #11927.)
- ec005df763: Yosef Yitzchok Wenkert (grandmother Leah); Elka, granddaughter of Menachem Mendel Wolf.
- 863bfdcd6a: Nachman Yehoshua, grandson of Kasriel Kastel (#4357), whose grandfather was Yosef Dov; Chana Silberberg, first cousin of Menachem Mendel Baumgarten.
- 727788b1be: Moshe Aharon Goldschmid (#31737) and Chaya Mushka née Chein (#31738); his grandmother Esther, daughter of Moshe Sofer-Schreiber of Bnei Brak (Chasam Sofer); great-grandfather Nochum Goldschmid, m. 5697 Chaya Devorah, daughter of Yechiel Tzvi (Hirshel) and Toiba Gurary; uncle Zushe Wolf; her grandparents Yosef Yitzchok and Esther Hadassah Matusof of Toulouse.
- c717d0ebe6: Yosef Menachem Mendel Namirovsky, grandson of Pinchas Korf; Shaindel Reizes.
- a0d6b5209d: Sholom Dovber Wolf and Rivka Matil HaCohen; his grandparents Wolf and Havlin, great-grandfather Efraim Wolf; hers Sholom Dovber and Nechama HaCohen, and Yosef and Luba Hertzel (#15602, #30550), great-grandfather Avrohom Hersh Cohen.
- d842e66165: Schneur Zalman Elfenbein and Chana; father Yisroel Yehuda (b. 18 Tammuz 5731), brother Yechiel. 3cd029f093: Dovid Elfenbein and Chana Leah Margaliyot.
- 7e8dc7a34e, 0d1a1f7e7d: Moshe Yaakov Zilber and Rivka; Aharon Yitzchok and Chaya Mushka; father Avrohom Chaim #747; grandfather Eliezer (son of Moshe Yaakov, grandson of Avrohom Chaim Naeh), d. 19 Adar 5770; grandmother Rochel Miriam, daughter of Pinchas Hamburger, d. 19 Nissan 5774; other grandfather Aharon Yitzchok Leichter, d. 19 Menachem Av 5754.
- 171d840587: life of Menachem Mendel Morozov (son of Chonye); chosson's great-grandfather Moshe Axelrod; kallah's grandfather Daniel Goldberg, Morozov's son-in-law, and Gershon Mendel Garelik of Milan.
- eab7658f6f: Maman, father Shlomo Chananya; Menachem Zev Greenglass.
- 3018691e73: Menachem Mendel Shmukler and Shaina Bracha; grandfather Yitzchok Dov Ushpal.
- a9cede5640: Meir Shlomo Wilhelm and Chasya Yocheved; Chaim Dovid Wilhelm grandfather on both sides; Moshe Aharon and Nachman Wilhelm, Azriel Zelig Slonim, Shmuel Elazar Heilprin.
- 5e1bd5c981: Tzvi Hirsh, son of Shmaryahu Aharon Lerner; Chaya Mushka Kaplun; her uncle Elishav, brother Mendy.
- 1778859501: Mordechai Shlomo, son of Aharon Avrohom Sirota; grandfather Chaim Dovber Zaltzman, great-grandfather Avrohom Zaltzman; Freida Menucha of Colorado.
- 981f7b46a3: Schneur Zalman, son of Moshe Dickstein, and Shterna Sarah. d414a54bab: a grandson of Chaim Ashkenazi of Tel Aviv.
- fb8fe61ebb: Ceitlin; father Yosef Yitzchok (b. Montreal), mother a daughter of Rafael Wilschansky, great-grandfather Aharon Eliezer, whose sister Sasha m. Yechezkel Feigin; kallah's grandmother Mrs. Nemes.
- 330b0e9af6: Menachem Mendel Halperin and Devorah Leah; Shmuel Elazar Heilprin; Yeshaya Hertzel, rav of Nof HaGalil (#2823); Avrohom Michoel Halperin; Yehuda Zundel Hager of Savran.
- ee1ba0e8b6: Schneur Zalman Lubetzky and Sarah.
- 4a9a848775: Menachem Mendel Chein and Chaya Mushka Greenberg (#26957, #26958); great-grandfather Shlomo Matusof, grandfather Yosef Yitzchok Matusof; her grandfather Shlomo Galperin, uncle Chaim Greenberg.
- f94972d998: Shmuel Korf and Braina Matzkin; his great-grandfathers Yitzchok Eliyahu Kosofsky and Mordechai Dov Altein (daughter Chana Rivka is his grandmother); hers Peretz Mochkin.
- 0b6c3982c3: Sholom Dov Ber, son of Arik and Galit Malkieli; Chaya Mushka, granddaughter of Menashe Chadad (#1461).
- 55ef5e66b4: Menachem Mendel Weintraub, grandson of Avrohom Abba and Yocheved Brook (son of Yisroel and Rivka, son of Chaim Shaul); Malka Esther, whose grandmother Rivka is a daughter of Yehuda Shmotkin.
- 06aa74af15: Menachem Mendel Mundshein, grandson of Yehoshua Mundshein and of Yosef Yitzchok (son of Meir) and Nechama (daughter of Dovber Junik) Itkin; Chaya Mushka, granddaughter of Yerachmiel Binyomin Klein.
- 385036b67c: Greenberg–Segal; grandfather Yitzchok Meir Greenberg; Chana Pesya, wife of Yishbam Segal.
- 8c14cdee22: Schneur Zalman Goldberg and Devorah Leah Shaina Moshkovitz (#13681, #13680); his grandfather Daniel Dov Goldberg.
- a81ee4ee1a: Shlomo, son of Aryeh Leib, son of Aharon, son of Mordechai Yehuda Aryeh Leib Cohen; Menucha Rochel Blank, whose grandmother Chaya is a granddaughter of Avrohom Leib Lev (b. about 5621 Kovno, wife Pesya Leah, Yekaterinoslav).
- a96dd491eb: Schneur Zecharyahu and Chana Bass; Yechiel Zecharyahu; mother's father Dovid Cohen (b. 20 Adar I 5706 Yerushalayim); her father Yair Bass of Kiryat Gat, grandfather Efraim Bass #1135.
- 8c2b552bfe: Elazar Ehrentreu and Chaya Mushka; grandfathers Elazar Ehrentreu and Yitzchok Yehuda Kubitshek.
- f9038714f2: Yisroel Bloy, grandson of Tuvia; Chana, granddaughter of Elimelech Shachar of Rechovot and Meir Friman.
- 6c766eb825: Shemaya Hecht, grandson of Moshe Yitzchok and Rivka (née Krinsky, daughter of Shemaya; m. R"Ch Elul 5701); Hadassa Rechel, daughter of Meir Yechiel Yehuda and Chaya Musia Goldberg.
- 83facc86a4: Menachem Mendel Kramer and Mushka; uncle Yosef Kramer, Little Rock. 755e003fed: Menachem Mendel Spindler and Rivka. 588de32e83: Yaakov, son of Avrohom and Tikva Gindi, and Gal. 4b3b283f0e: 
- 3970488c33: Menachem Mendel, son of Yitzchok and Rochel Sarah Shloma; Raizel, granddaughter of Yosef Yitzchok Gutnick.
- Bar mitzvah teshuros (79c7dc3877, 8e389c1fcf, c43bd6d966, bec0a3d4f2, 9d18298f83): only the grandparents matter; nobody under 18 goes on.

### Read in d8be3be081 (Beis Rabbi, ch. 24), not entered yet

- Shimon Posner #12348, his son ("the Harav SH"), Avrohom Posner (d. 1 Elul 5639), Mordechai Shimon, Moshe Yisroel of Dubrovna; the mother a daughter of Menachem Nochum Frumkin (d. 9 Iyar 5640), son of Moshe, son of Menachem Nochum of Shklov (father of Alexander Sender #7842, son-in-law of R' Aharon of Strashelye).
- Tzvi Hirsh Azimov #261's second wife Elka, daughter of Yehoshua Heschel Levin, later wife of Meir Simcha Chein, d. 8 Iyar 5734: check #29673.
- Levi Yitzchok Schneerson, father of Shmaryahu #3615 and Shneur Tzvi Hirsh #3703, is a son of Boruch Shmuel #3564; the tree has #2150 under Boruch #3501, and again as #22064. "Chaya Dabba" #25802 is Boruch Shmuel's wife there, Chaim Avrohom's on the tree.
- "Klotzker" for Eliyahu #834 and Freida #2062 comes from their son Boruch's father-in-law, Binyomin Kletzker. Freida d. 16 Sivan 5573.
- Sholom Shachna #3813, son of Noach Altshuler; siblings Matil (m. Yosef, son of Yissochor Ber Kobilniker) and Yehoshua; Noach's brother Yehuda, his son Nochum Azriah Aizik (d. 18 Kislev 5629), Dovber, Yeshaya Michel Chanin. Daughters of his second wife Rivka of Karlin: Devorah (m. Chaim Chaikel) and Esther Hadas.
- Avrohom Sheines #733, son of Tzvi of Shklov; his sister m. Nochum, father of Yitzchok Nota.
- Moshe, son of the Alter Rebbe: wife Shifra d. 7 Teves 5609; daughters Sarah Rivka (m. Nochum Yosef; sons Shneur Zalman, Chaim Tzvi, Pinchas Eliyahu) and Rochel (m. Moshe Tzvi Fundaminsky; children Shneur Zalman, Miriam m. Shlomo Segal of Teveria, Devorah m. Shneur Zalman Shmerling, Rivka Hinda m. Zalman Chaim Rivlin).
- Yaakov Mordechai Twerg (b. 5554 Mohilev, to Chevron 5592): sons Shneur Zalman (d. 14 Kislev 5647), Shaul (b. 5583, d. erev R"Ch Cheshvan 5656), Yisroel (5588–5649), Yehuda Leib (b. 5595). Yona Zev Mendelson d. 27 Teves 5647. Chaim Avrohom d. erev R"Ch Tammuz 5608; his son Dovber m. 5569.
- To look through: www.alter-rebbe.org, archive records of the Alter Rebbe's family (Russian).

## Ancestry still to add

- The Shpoler Zeide isn't on the tree. Chabadpedia: הסבא משפולי (two of that name, cousins); descendants named under Geisinsky (Moshe Aharon, Sholom Dovid), Pesach Moshe Zeide, Yom Tov Ehrlich, Horenstein (#2654), and #2057.
- Not on it: the Baal Shem Tov (Berel Slobodyansky #3472 is told as a descendant), R' Elimelech of Lizhensk (brother of R' Zusha, who is on), the Apter Rov, the Kozhnitzer Maggid, the Chozeh of Lublin, R' Menachem Nochum of Chernobyl, R' Leib Sarah's (Yaakov Mordechai Twerg #25356 is told as a grandson), the Levush, the Panim Meiros (Kletzker #3580: his father Moshe Eisenstadt #22149, son of Michoel, son of Meir), the Tosfos Yom Tov (Pinsker, Tumarkin).
- On it already, with descendants to compare: the Maggid #110, Avrohom HaMalach #684, Aharon of Karlin #660, Asher of Stolin #885, Chernobyl #1603 and #1114, Cherkas #3045, Hornosteipel #1291, Ruzhin #2536 (mother Chava, daughter of Malka, daughter of R' Menachem Nochum of Chernobyl), the Chasam Sofer #1690, R' Levi Yitzchok of Berditchev (daughter Liba Tirtza, wife of Aharon Walless; Yosef Simcha Bunim; Yekusiel Zalman).
- Chasam Sofer's children: Ksav Sofer #12677 (sons Simcha Bunim, father of Akiva; Shimon of Erlau #12678), Shimon of Cracow (son-in-law Akiva Kornitzer #2238), Yozef Yuspa (son-in-law Yehuda Grunwald); sons-in-law Dovid Tzvi Ehrenfeld #12680, Eliyahu Kornitzer then Shlomo Zalman Spitzer (Gittel), Moshe Tuvia Lehman (Simcha).

## The Rebbe ben achar ben to Dovid HaMelech

Asked by the owner. Told, but not proven, and no list of names: R' Yeshaya Horowitz of Tzfas (Eden Tzion, p. 161) in his father's name, that R' Noach Altschuler, the Tzemach Tzedek's grandfather, was from the stock of R' Yechiel Hillel Altschuler, author of the Metzudos, who's told as from Dovid HaMelech. R' Yehoshua Mondshine and others question it: the author of the Metzudos was still alive in 5553, when the Tzemach Tzedek was a child. (Chabadpedia: יחיאל הלל אלטשולר, מלך מבית דוד.) So it isn't on the tree. The line through the Alter Rebbe and the Maharal is.

## Done Dec 31: kinds of mistake found, and how to look for more

- One man standing twice (a son under his father; the same man under his father-in-law): 28 men joined where the name and town are the same, nobody else on the tree fits and the two fathers are of one generation. About 55 more pairs share a name and a town but somebody else could be meant: left apart.
- One woman twice (a daughter under her father; a wife with no parents): 3 joined, about 25 likely ones left apart (Leah Wolf née Refson, Chani Drizin née Schlanger, Chaya Popack née Rimler, Devorah Hershkop née Kurant...).
- One woman as two wives of her husband: 11 joined. Four men who were two people of one name parted (Levi Yitzchok Matusof, Azriel Zelig Volpo, Schneur Zalman Kenig, Boruch Kaplan).
- Wives whose fathers are named in their husbands' articles ("בת ר' ..."): about 90 entered, each read against its sentence. Where a man married twice, look which wife the sentence is about.
- Still two wives and not settled: Yitzchok Sandroy (Sagiv Amit's daughter?), Avrohom Yitzchak Rabinowitz of Mevaseret Zion (Chana Miriam, on the map Odelia), Moshe Shmuel Oirechman (Nava Pnina, on the map Faiga), Dovid Feldman (Chaya Rivka, on the map Chana), Sholom Bruchstat, Shmuel Perlstein, Nechemia Vogel, Shabsi Alpern (Esther, on the map Yael), Yaakov Stambler.
- A fresh sample of 60 (seed 3141): 55 read against their articles, 5 known only from l'chaims or teshuros and not read again: no wrong fact, one gap (a wife's parents told in the article and not on the tree; since entered).

## Mistakes still to fix

**One person or two, not settled:** 15313/19727, 5642/26454, 5834/16183, 6191/11416, 9985/13492, 7477/22206, 10215/21707, 5213/17934, 11579/24395, 1954/11886, 7559/23656, 23935/31164, 20404/27297, 16561/28950, 6420/30151, 22526/29770, 21045/27610, 18907/2498's mother, 11644/12567, 13645/24577, 5193/15672, 5973/9145, 6693/22746, 19850/22625, 14464/23950, 15534/27339. **Two people:** the two wives named Shifra of Moshe Kazarnovsky #1698; Turnheim 3647/19198; Shlomo Galperin 3832/24863.

**To check:**
- Yisroel Halperin of Herzliya #3082: his article says he had no children, Ephraim Dagan's says Leah Dagan #8161 is his daughter.
- Mothers: #12691/#12690 Chaya Tzivia Gruzman, #26947/#27966 Mushky Schwei/Gurary, #32153/#13706 Devorah Leah Rosenblum/Mayzlesh. #1164/#10316: a father-in-law who may be the man himself.
- #4126 Shneur Zalman Hendel stands under #2431, told as a son of #3202. Shlomo Zalman Havlin #3853's sons Moshe and Yosef Yitzchok were tied to #1515 and #2603, sons of #490. #17001 Esther Rochel Paltiel is a daughter of #2610; #15584 Dovid Feinberg a son of #2341.
- Wives named otherwise on the map: #451 Tal, #2107 Kamenitzky, #4357 Kastel, #3639 Segal.
- "Sons" with another family name, likely sons-in-law: #25237, #18809, #18969, #18070, #17757, #4025, #22977, #4633, #23518, #4761, #25219.
- Maybe one person: Levi Yitzchok Freydin #2152/#14162; Naftoli Hertz Majeski #10197/#18247/#18249; Naftoli Hertz Dolitzky #15566/#23904; Dovid Okunov #545/#8777; Efraim Okunov #13462/#25487; Oirechman #10811/#15363; Mochkins #4836/#6833, #3847/#19049, #17851/#20507, #16918/#21530; Slavins #5349/#6049/#9312, #2489/#8614, #2491/#13749.
- A year of passing or a son's year of birth stored as his own birth: Aharon Leibov 5672, Eliezer Cunin #12014 5664; Avrohom Baranetzky b. 5692.
- Chanchie Shemtov #10131 is listed as "Shayna Shemtov".
- `check.py` names three born in 5769 (Menachem Mendel Flint, Shmuel Browd, Yisroel Binstok): nobody under 18 stays on.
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
