# The owner's review of the Dec 23 films (film_part1/2/3.mp4): every item, in the order sent

**Read FILM_FIX_LIST.md too.** It copies a document made in ANOTHER chat (not this session: its log has no message between
18:53:39 and 19:56:43 UTC on Dec 23, and it never made a document), where the owner went on with the review from after item 26,
from about 19:00 to 19:50 UTC. That chat has the owner's own words; the document is its summary and knows none of the 26 items
here. Asked the owner to find it and have it put every note into the document. Where the two differ, the document wins (it says so itself):
its rule that no country is named but the Soviet Union and Latvia at the expulsion, Nazi Germany and the two zones of Poland
replaces items 8, 11, 19, 21 and 23 here, and its caption for the exile replaces item 26's. What only this list has still
stands: the borders to the sea, the blur, the pace, 1812 on its roads, Haditch's grey dot, Kremenchug and Poltava, Niezhin, the two
gezeiros, 1915's zones, the Civil War, the arrest caption.

Times are in the film named. Status: open until fixed and checked in a render.

1. **Part 1, 1:08** (19 Kislev 5533, 15 December 1772): border lines in Prussia are broken: a short line stands
   inside Prussia ending in the middle of the land, and the line by Danzig stops before it reaches the sea. (open)
2. **Part 1, ~1:24-1:30** (1774, the Baltic coast by Shavel and Kovno): the borders of Lithuania with Courland and with
   Prussia stop short of the coast, and the country colours leave a strip of land along the sea. The owner expects
   this all over. Likely one cause (the country shapes coarser than the coastline): fix at the source for every border
   set, then check every coast in all three films. (open)
3. **Part 1, ~1:24-1:31** (Liozna to Vilna, to make peace with the Vilna Gaon): the journey does not feel fluid,
   "somewhat glitchy"; it should feel beautiful and smooth. Measured: no dropped or doubled frames, the camera and the
   red line speed up and slow down smoothly, text moves by fractions of a pixel. So the roughness is the pacing (items
   4-5): short camera swoops (2-4 s, pans up to 380 px/s, quick zooms) between stops, lines at different speeds. (open)
4. **Part 1, ~1:33-1:37** (1776, Liozna to Horodok, nasi of the chassidim in Lithuania): an insanely fast jump. Measured:
   a 3.4 s zoom in (1.26 -> 2.39) straight into a 1.8 s line, then a zoom back out 3 s later. (open)
5. **All films: uniform pace.** Ordinary journeys (no caption or discussed reason to differ) should go at one
   consistent speed. Measured in Part 1: the red line runs anywhere from 52 to 680 px/s on the picture (mostly 300 or
   420; the flight of 1812 500-680; Kostroma 650; Rostov 76-186), camera moves last 2-10 s with pans of 75-380 px/s.
   Make one standard pace for lines and camera moves, keep only the deliberate exceptions, and list those. (open)
6. **Part 1, ~1:39-1:45** (the pan away from Liozna and Horodok before he sets out for Eretz Yisroel): looks glitchy
   (the owner will check another player too). Measured: 5.8 s, zoom 2.39 -> 0.64, pans to 230 px/s. Check this one for
   shimmer in the terrain and thin lines while zooming out (that looks glitchy even with smooth frames). (open)
7. **Pace overall: "a little too fast"**, not slow, just a bit slower than now (with item 5's uniform pace). (open)
8. **Part 1, 3:14-3:46** (the Alter Rebbe in Peterburg, 1798): RUSSIAN EMPIRE runs over Lake Ladoga; bad placement.
   Cause: nameplan2.py has no check for lakes (a lake inside a country counts as its land). The same view at 4:05-4:21
   has the name on open land south-east of Peterburg (screen 1250,683): use that. Add lakes to the planner as places a
   name may not stand, then check every country name in all three films for water under it. (open)
   Also (the owner): the first arrest and the second have the name in different places in the same view. When the camera
   comes back to a view it had before, a country's name stands where it stood the first time, unless something is in the way.
9. **All films: the background map is blurry** while the names are sharp. Cause (measured): each background is one fixed
   picture (w1745 3700 x 2656, w1813 4600 x 3056) that the camera enlarges: over 1x for 66-100% of the time in every Part 1
   piece, 2x at Peterburg, 3x in the closest Liozna view. Redraw the backgrounds (terrain, rivers, coast, borders) at
   about 3x from the elevation tiles, or close-up pictures for the close views; check Part 2, which has some close-up
   pictures already. The world map is mostly under 1x. Changes every picture: a full re-render, on Modal. (open)
10. **Part 1, 4:03** (14 December 1800, north-west of Peterburg): the border of Russia with Swedish Finland stops before the
   sea. The same fault as item 2. (open)
11. **Part 1, 4:21-4:26** (July 1801, Peterburg to Liadi): RUSSIAN EMPIRE stays up beside Peterburg after the camera pulls
   back; right for the close view, wrong for the wide one, where the empire fills the picture. The same at 3:57 (the second
   arrest, on the way there) and about 7:50 (the Tzemach Tzedek's way home, since this morning's hand-over fix). Each view
   gets the spot nearest the middle of the country in that view; between two views the name fades out as the camera starts
   to move and in at the new spot, never sliding across the map (the owner's 3:17 am note). Look for every wide view that
   keeps a close view's spot, in all three films. (open)
12. **Part 1, 4:45-4:47** (Napoleon invades, 24-26 June 1812, above the Duchy of Warsaw): the front is jumpy as it starts.
   Seen frame by frame: (a) a small patch with a broken bit of outline sits by itself at the Duchy's north-west corner
   from 4:45.0 to 4:46.2; (b) at 4:46.3-4:46.5 it shoots up into a hump, a second bit of line shows above the Duchy, and
   the two pieces snap together along its north edge in about 0.2 s; (c) the main piece changes shape as it grows (sliver,
   sharp point, rounded, then square-cornered at the bottom). Make it one even shape that grows smoothly from the border,
   its outline whole on every frame (zones1812.py). This morning's check covered only names that move, not the fronts:
   go through every front frame by frame, 1812 (to the end), 1915, 1939 and 1940. (open)
13. **Part 1, 4:55-5:12** (he flees Liadi, Napoleon closes in, the push east along the road): still jumpy, not fluid; the
   owner has asked for this repeatedly. Seen and measured: (a) the front runs up to Liadi, stops dead at 4:55.3 for about
   1.5 s, then creeps on in uneven steps (some frames nothing, some several times the average) to about 5:04; (b) his red
   line goes in starts and stops from 4:59.5 to 5:03: about 150, 390 and 290 px/s with a halt between each, then still
   for 4.5 s; (c) at 5:04.2, as the road push begins, a small knob pops out of the front's tip, and at 5:04.9 a second
   bulge swells above it, two shapes growing at different speeds; the knob runs ahead all the way past Dorogobuzh.
   Make the front and his line each one continuous movement, starting and stopping gently, the front drawing out into the
   road corridor as one shape with no knob (zones1812.py: the change from the August front to the road corridor), true to
   the dates. Accept it only on two checks: the ground taken per frame changes evenly, and the frames watched one by
   one. (open)
14. **Part 1, 4:44 to the end of 1812** (the owner: "shouldn't Napoleon's army properly be following the roads rather than a low
   poly smoothed line"): yes. Now the strip to Moscow runs along 11 hand-placed points joined by straight lines (ROAD in
   zones1812.py), while the Alter Rebbe's red line is on the real road, so the two drift apart; and west of Smolensk the
   front is 24 shapes drawn by hand (held_1812.json) blended into each other, following no road. Do: the strip built on
   the same road as his line (roads.py's network), point for point, the buffer kept around it; the summer advance led by
   the columns on their own roads with their dates (sources first, no guessing), the land between filling in behind them;
   kept as one smooth shape (item 13), not thin fingers. This is also where item 13's knob comes from: the strip's head is
   drawn at 4 km wide and the land beside it fills out over the next four days. While there: the retreat runs back along
   the same road, check the turn by Maloyaroslavets. The other fronts (1915, 1939, 1940) are to be looked at too. (open)
15. **Part 1, 5:36-5:41** (the Alter Rebbe's body brought to Haditch): the dot is grey at Piena from the histalkus and all the
   way, then turns red on reaching Haditch. No reason for it: journey.html gives a leg's own colour ('col') to the dot only
   while it is on that leg. Keep it grey at Haditch until it fades; the Mitteler Rebbe's own red dot comes in at
   Kremenchug (journey.py's carry copies the red: change both). (open)
16. **Town sizes, Kremenchug and Poltava** (the owner: the size of a somewhat important chassidishe town, only if it was one then).
   Kremenchug: CHABAD_TOWNS has it from Sept 1812 (the Alter Rebbe sent the Mitteler Rebbe there to find homes, meaning to
   settle; the Mitteler Rebbe's months there). Nothing found of a Chabad community before that (Chabadpedia: the first
   known chassid there is the Alter Rebbe's grandson Reb Aharon, later its rav). alter_rebbe draws it in the chassidishe size,
   but mitteler_rebbe has it under 'small', so it shrinks at the join (5:39-5:42). Take it out of 'small' (not the capital
   size: the owner, Dec 15). 'small' overrides Shklov there the same way: the same fix.
   Poltava: plain is right in 1812-13, nothing found of a Chabad community there then. Its Chabad rav, Reb Yaakov Mordechai
   Bezpalov, served over 30 years until 5676, so from about 1885 at the latest; in 5651 (1891) chassidim proposed that the
   Rashab move to Kremenchug, Poltava or Tchernigov. Never put in CHABAD_TOWNS, though the owner named it on Dec 20: add it
   from about 1885 (on screen in rashab, 9:12), with the start off the picture; look into Tchernigov for the same years. (open)
17. **Part 1, 6:34-6:37** (1827, Homel to Haditch): the Mitteler Rebbe's way there should go through Niezhin, as his way back
   does (the owner's reasoning; the sources name no road). It is on the same road already but passes 5.7 km beside the town's
   dot, while the way back goes right to it. Route the way there through Niezhin itself, with no stop (the owner, Dec 19: no
   stops on the way to Haditch); the 1813 leg Haditch to Shklov (5:50) misses it by the same 5.7 km: the same. Then look for
   other legs whose line passes just beside a named town on their road, in all three films. (open)
18. **Part 1, ~7:36-7:42** (the end of the asifa, 1843): one word for both gezeiros. The caption has the ban on Chassidus
   "dropped" and the secular studies decree "cancelled", as if they ended differently; the source says one thing of both
   (Chabadpedia: the minister withdrew all his proposals). Wording put to the owner: "Yidden across Russia fast and daven for
   him, and in the end the government gives in and drops both gezeiros: the forced secular studies and the ban on learning
   Chassidus". Change it in tzemach_tzedek.py, work/history/captions.py and data/history-lives.json, history-records.json
   (the site's timeline has the same line). (open)
19. **Part 1, 9:13-9:33** (Nikolaev, the Rebbe's birth, 1902, and the move to Yekaterinoslav, 1909): RUSSIAN EMPIRE looks silly
   there. Seen: it slides off the top as the camera leaves Lubavitch (9:12), and a second later the same name rides up from
   the bottom edge and settles just over Nikolaev, at the empire's southern tip, as if it were a local name. The planner puts a
   name in the middle of the land on the picture, whatever part of the country that is. Do: where the country runs on past
   the picture, its name leans toward the side the rest of it lies on (here up, in the open land in the upper part of the
   picture, not at its edge); and a name never leaves at one edge and comes in at another within one camera move: it fades in
   once the camera has settled. Check both rules on every country name in all three films.
   Also seen there, 9:24-9:29: the family's red line runs straight through the name (between EM and PIRE). nameplan2.py does
   not know someone else's journey ('others'): add those lines to what a name keeps clear of. (open)
20. **Part 1, ~9:36-10:05** (1915, the German and Austrian occupations): the zones do not fit the borders. Seen at full size at
   9:52: (a) a yellow-green strip of Poland left uncovered all along the German border, from Kalisz past the Vistula; (b) the
   same along the Austrian border: a blue-green patch by the Vistula and the San, a square block beside it, a thin strip east
   of it; (c) a short line sticking up into the Austrian zone from the border, ending in nothing; (d) that border running in
   square steps while the others follow the land; (e) east of the front, the part of Austrian Galicia the Russians still held is a
   dark green scrap with a stray diagonal line through its bottom and a bare sliver under it; (f) small leftover bits where
   the front ends by Bukovina. Cause: rashab draws two maps over each other, its own (w1813, the borders of 1815) and the
   war's (w1915), whose borders do not agree. Do: one set of borders for both; every bit of Russian land west of the front
   belongs to one zone or the other, right up to the border, no gap or overlap; no line that ends in nothing; the
   Russian-held part of Galicia clean, with the front as its edge. Check by machine (land west of the front in no zone = 0
   pixels, on every day) and at full size, not on small sheets: this was missed in the Dec 23 check. The same check on every
   occupation in Part 2 (1939, 1940) and on 1812. (open)
21. **All of Part 1: RUSSIAN EMPIRE / RUSSIA / SOVIET UNION, the whole placement** (the owner: "you fucked up on your Russia
   placement judgement ... Maybe it doesn't always actually have to be in frame"). RUSSIA by Rostov goes (rashab 10:10-10:20,
   frierdiker_rebbe 10:20-10:34). The rule from now on, over items 8, 11 and 19 where they differ: Russia is named when the
   picture shows a good part of it, or it stands beside another country; there it sits in the middle of its land on the
   picture. A close view wholly inside Russia has no name for it: Peterburg, Lubavitch, Liozna after 1793, Nikolaev, Rostov,
   Kostroma. It comes back each time the camera pulls back (the owner, Dec 18, wanted it seen, so every wide view has it).
   Told the owner that this takes it off the long Lubavitch views too. (open)
22. **The Russian Civil War, proper moving borders** (the owner, again: "I still rlly want proper civil war border moving
   situation"; first asked Dec 21). Now 1917-1920 goes by in about two seconds at 10:10, close in on Rostov, where no front
   could be seen: it needs its own time and a wide view, from the winter of 1917-18 to the spring of 1920, with the Rashab in
   Rostov all through, and on to 1921-22 at the start of frierdiker_rebbe. No ready day-by-day data was found (Dec 21 and 23:
   Cliopatria one shape a year with no Denikin; CShapes outer borders only; the ArcGIS map one snapshot, Oct 1919;
   sovrhistory.ru events only). So: trace the fronts from dated maps, closer together where they moved fast, each checked
   against the dates towns changed hands (Rostov itself first), and move smoothly between them; the same smoothness and
   no-gaps checks as items 12-14 and 20. The biggest job on the list. (open)
23. **Part 1, 10:37-10:45** (1924, Rostov to Leningrad, the wide view): ESTONIA stands up by its north coast, not in its middle.
   Cause: nameplan2.py gave it one spot (59.2 N) for 10:37-11:20, chosen because the close view of Leningrad right after
   (10:45-11:20) shows only Estonia's north. In the later wide view (11:45) it is in the middle (58.7 N). The same fault as item
   11, the other way round. Do: in every view that holds still, a country whose whole (or nearly whole) land is on the
   picture has its name in the middle of it, full stop; a close view with only a piece of it gets its own spot, or no name.
   The planner may never trade the middle in one view for being seen in another. Then measure every country name in every
   view of the three films against the middle of its land there, and go through the worst ones by eye at full size. (open)
24. **Part 1, 10:47-10:55** (the arrest of 15 Sivan 5687): the owner's pick, "For now but I'll prob have you change later": "The
   Frierdiker Rebbe is arrested in Leningrad for spreading Yiddishkeit in Russia", in place of "For years ... The GPU arrests
   him". Turned down: a long version ("AI slop cringe"), any "keeping Yiddishkeit alive" ("fucking horrible"), a list of what he
   opened (too narrow). Its time on screen shorter to match (10 s now). Change it in frierdiker_rebbe.py,
   work/history/captions.py, data/history-lives.json and history-records.json. Before the final render, ask whether the owner
   still wants this wording. (open)
25. **Part 1, 10:45-11:12** (Leningrad close up, 1924-27): borders and the name. Seen: Estonia's border with Russia stops short of
   Narva Bay; Finland's stops short of the Gulf by Leningrad; both run in straight pieces and square corners, and the line over
   Lake Peipus is a rough loop, over Ladoga a few straight strokes; the coast is blocky (item 9). SOVIET UNION comes off this
   view (item 21). The same border fault as items 1, 2, 10 and 20, so fix it once for every map and year: every border
   between two countries runs all the way to the sea or to another border, on the coastline the picture draws; each is as
   detailed as the coast beside it (a better source, or the rivers and treaty lines it followed), not straight pieces; over
   a lake a proper line. Check by machine for border ends that touch nothing, in every border set of the three films. (open)
26. **Part 1, 11:14-11:20** (1927, exile to Kostroma): take "Gimmel Tammuz:" off the caption (the owner's reason: not to hand the
   meshichistim a link to Gimmel Tammuz 5754). New: "The sentence is changed again, to three years of exile in Kostroma, and he
   leaves Spalerka". Change it in frierdiker_rebbe.py, work/history/captions.py, data/history-lives.json and
   history-records.json. The 1994 caption (Part 3, the histalkus) keeps its date. The running date in the corner shows
   3 Tammuz 5687 for about a second there as it counts through the days: told the owner, left as it is unless they say. (open)

Asked, no answer yet:
- Part 1, 2:42: POLAND–LITHUANIA stays up about a second after Poland's last land is gone. Take it off with the land?

Taken back by the owner: PRUSSIA off centre at Part 1, 2:42 (the camera pans right after; leave it).
