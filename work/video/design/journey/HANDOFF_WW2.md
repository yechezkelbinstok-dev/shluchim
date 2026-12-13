# Handoff: the two WW2 clips

Written at the end of the session that built everything below (Dec 2026), for the next session to finish the work without
guessing. Read all of it before changing anything. The owner's words are quoted where they set a rule.

## First: finish the Eretz Yisroel and 1915 clips (stopped mid-render when the session ended)

The fixes below are all in the repo; the clips just need rendering, checking and sending.

**Where it stands.**

- `out/il1929_clip.json` (101.5 s) and `out/ru1915_clip.json` (21.6 s) are final.
- They were not rendered with the last fixes, so the final picture has not been reviewed.
- `eretz_yisroel1929.mp4` in the repo is still the older render (renamed from eretz1929.mp4). The repo has no 1915 mp4 yet.

**What changed since the owner last saw Eretz Yisroel.** The owner's complaint was names clipping in and out and goofy
highlighting.

- **Names are decided frame by frame** (see "How names work now").
  - Before, Be'er Yaakov hid behind Rechovos days before he got there.
  - Before, Meron dipped out and back in within a second.
- **Short showings are dropped**: under 1.5 s for a stop, under 3 s for any other name. Before, Lod and "TRANSJORDAN"
  flashed briefly.
- **Lod and Rechovos are no longer marked on the first train ride.** The old layout always hid those marks anyway, so this
  matches what the owner saw.
- **"TRANSJORDAN" now shows** east of the Jordan on the map. The old layout never showed it. It is correct for 1929, but the
  owner hasn't seen it.
- **The pause on arriving in Yerushalayim went from 2.8 s to 5 s**, so the kriah caption (23 words) is readable: 5.6 s instead
  of 3.4.

**What changed in 1915.**

- **Camera views are kept inside the map** (journey.py `view()`). Before, the camera sat pinned at the map's edge, then rushed
  to catch up: 640 px/s going into Rostov. Now the most is 440 px/s, and the clip went from 31 s to 21.6 s.
- **The Orel pause went from 3.2 s to 5 s**, then (the owner: no idle waits) to 2.5 s; the invitation caption gets 3.6 s.
- **The rest was reviewed and is fine.** That covers the front and held zones, the stops, and the captions without dates.

**Steps** (from WORK/design):

1. Render:
   - `CLIP=ru1915 node render_journey.js out/ru1915.mp4 4` (about 2 min);
   - `CLIP=il1929 node render_journey.js out/il1929.mp4 4` (about 10 min).
2. Review both at 2 frames a second (see "How to check a clip"). Expect no names flashing, no rushing, and readable captions.
3. Make the share copies (crf 21, see step 8 below):
   - `journey/eretz_yisroel1929.mp4` (replace the old one);
   - `journey/ru1915.mp4`.
4. Commit, push, and send both to the owner.

## Dec 13: tested without the zones (route, clock, camera, names, captions)

Built as test copies with the zones left out (journey.py then needs no zones bin), probed and looked at:
- **Even clock through the invasions.** One long span bent the clock (the monotone cubic): in pl1939 the first days crawled
  and the siege raced, so the Varsha fire caption had 4.6 s. The spans are now cut into pieces of a few days (`_even()` in
  each itinerary, as ru1915 does by hand): 9.3 s.
- **New York.** The camera closed in on Manhattan (`ny`, the w1939ny layer at zoom 12+) two days before the ship arrived, so
  the ship crawled the last day for about a minute (pl1939 was 168 s). New York is at the very edge of w1939 and w1940, so
  the camera could not centre on it at a middle zoom either. Both clips now have `m1930us` as a layer (the sharp map of the
  American northeast made for rr1930, the same Mercator, lon_0=-25) and come in to the harbour view as in rr1930, with
  `stretch` 1.5 on the crossing. pl1939 67 s, fr1940 65 s. speed.py: 382 px/s at most.
- **Captions on arrival** in New York (as the owner wants for Chicago), and short stops so the long ones can be read:
  leaving Varsha (rescue caption 10 s), the visas (4.7 s), New York (4.5 s).
- **Names.** pl1939 opens close on Otwock and Varsha (25 km apart: at the Poland zoom their names cannot both fit), so the
  drive is seen, then pulls back to Poland; Otwock's name goes once as it pulls back (as the crowded stops in il1929). The
  `north` view reaches further south, so Varsha is not under the long rescue caption. In fr1940 Marseille's name is fixed on
  the left of its dot (`sides`, new in journey.py/html), clear of Nice's while the camera is over all of France.
  probeout.js: no fades on screen in fr1940; in pl1939 only Otwock's one.
- Tracing: the owner's video came from the Drive folder again (ww2_4k.mp4: AV1, 3840x2160, 30 fps, 13 min). Its date stamp
  checks the timing: 12 Sep 1939 15:00 at 5.71 s, 15 Jun 1940 08:00 at 110 s.

## What the two clips are

1. **pl1939**: the Frierdiker Rebbe's rescue. Otwock → Varsha (through the siege) → Berlin → Riga → by air to Stockholm →
   Göteborg → past Bergen → New York, Sep 1939 to Mar 1940. Itinerary with sources: `journeys/pl1939.py`.
2. **fr1940**: the Rebbe and Rebbetzin leave France. Paris → Vichy → Nice → Marseille → (Toulouse) → across Spain → Lisbon →
   New York, Jun 1940 to Jun 1941. Itinerary with sources: `journeys/fr1940.py`.

Each is one continuous shot, like the Eretz Yisroel 1929 and 1915 clips: no fades, no cuts, a steady pace, no jumps. The
owner: "do them right … like by Napoleon" (no back and forth).

## What is done

- Itineraries, captions and camera views (`journeys/pl1939.py`, `journeys/fr1940.py`). **The captions are approved: do not
  reword them and do not add any.**
- All maps built, colour-matched and checked, in `out/`:
  - pl1939: `w1939` (main), with sharper layers `w1939eu`, `w1939pl` and `w1939ny`;
  - fr1940: `w1940` (main), with sharper layers `w1940fr` and `w1939ny`.
  - Their specs are `work/video/design/frames_<name>.json` and they are entered in `frames.json`.
- Railway lines (`data/naturalearth_roads/`) for every leg. Routing was tested and every rail leg routes.
- The border pieces the zone scripts need: `data/history-ww2-zone-borders.json` (Stanford month sets S1939-09 and S1940-06).
- One of the two Poland traces: `work/history/video_trace/ww2/sov_poland_1939.json` (Soviet-held area, 37 days).
  - `axis_poland_1939.json` is also there, but it is not used. It came out noisy, with holes where the video's labels sit, so
    the method changed to Poland's own blue area plus the Soviet area.
- The zone scripts `zones1939.py` and `zones1940.py` are written but have **never been run**, because their traces are missing.
- `journey.html` draws the zones: German-held hatched dark blue-grey, Soviet-held hatched dark red, a dark edge line. The
  front slides between the traced days.

## What is left, in order

1. **Make the work folder**:
   `bash work/video/design/journey/setup_workdir.sh /some/scratch/dir`. Everything below runs in `/some/scratch/dir/design`
   unless it says otherwise.
2. **Get the owner's video.**
   - This is `ww2_4k.mp4`: the 4K "World War II Every Day with Army Sizes", from the Google Drive folder the owner shared on
     Dec 11. It is not in the repo and must never be committed.
   - If it can't be fetched, ask the owner to share it again. Don't work around bot checks.
   - Put it in `/some/scratch/dir/video/`.
   - The tracer also needs `ffmpeg` and `tesseract`.
3. **Trace the two missing areas** (from `/some/scratch/dir/video`). Each takes a while; run it in the background.
   - `python3 -I ../tools/tracer.py w2_pl_pol.json` makes `pol_poland_1939.json`, Poland's blue area day by day,
     31 Aug to 8 Oct 1939.
   - `python3 -I ../tools/tracer.py w2_fr_axis.json` makes `axis_france_1940.json`, the Axis olive area over France,
     May to Jul 1940.
   - Video timing, already in the configs:
     - Poland: 13 Sep 1939 is at t = 5.71 s, 2.6 days per second;
     - France: 15 Jun 1940 is at t = 110 s, 2.618 days per second.
     - Each frame's date stamp is read by OCR and wins over this estimate when they are within 3 days.
   - Colours, as OpenCV HSV (low hue, high hue, low sat, high sat, low val, high val):
     - Axis olive 18-60, 28-95, 70-160;
     - Soviet brown 6-17, 70-170, 110-215;
     - Polish blue 100-116, 60-200, 140-240.
   - The map fit is `fit_mill.json`: Miller projection, the same fit as for the WWI video.
4. **Build the zones** (from `design/`):
   - `python3 -I zones1939.py`
   - `python3 -I zones1940.py`
   - They write `out/zones19xx.bin`, `.json` and `_check.jpg`.
   - Then the border changes on their real days (Dec 13; the owner: "you have to properly do the dates where the de facto
     border changes. Like in France, Poland"): `python3 -I zones_dated.py 1939` and `python3 -I zones_dated.py 1940` write
     `out/zones19xx_d.bin` (what the clips use: states for ground annexed on some day, and the Lublin and Suwalki
     hand-backs of 4-9 Oct 1939). `python3 -I dated_borders.py` adds each map's `events` (the pieces that change hands, with
     their days and sources in the script) and `bver` (the border lines after each day's changes); the maps in `journey/out`
     already have them. It also gives the Channel Islands a fill of their own on the 1940 maps.
   - Other ground the Germans held is set in each clip's `zones` as `whole` (a fill by name, the occupier's colour and
     hatching from its day): Bohemia and Moravia, the General Government, Denmark, Norway, the Channel Islands (the owner,
     Dec 13: "why the hell are places like Czechia not shown as under Nazi control, clearly?").
5. **Check the zones before anything else.** Open each `_check.jpg` and compare it with known events. For Poland: the
   Germans at Varsha by 8 Sep, the Soviets crossing on 17 Sep, Varsha surrendering on 27-28 Sep, the last fighting at Kock
   on 6 Oct. For France: Sedan on 13-14 May, the coast at Abbeville on 20 May, Paris on 14 Jun, the armistice line from
   25 Jun. Look for holes, specks and ragged coasts. The owner's standard is quoted under "The rules for front lines".
6. **Make the clips**:
   - `python3 -I journey.py pl1939`
   - `python3 -I journey.py fr1940`
   - Look at a few frames first, for example `CLIP=pl1939 node shootj.js 3 20 60`, which writes stills at those seconds.
   - Then render with `CLIP=pl1939 node render_journey.js out/pl1939.mp4 4` (4 workers; roughly 10-15 min for 90 s).
7. **Review every part** (see "How to check a clip").
8. **Share copy, commit, push, send**:
   - `ffmpeg -i out/X.mp4 -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -movflags +faststart journey/X.mp4` (about
     70 MB);
   - add a README section;
   - commit and push (see "Git");
   - send the clip to the owner.

## How the zones are made (zones1939.py, zones1940.py)

**Our own map is the base, never the video's.** The video gives only who-holds-what, roughly; coasts and borders come from our data.

**Poland** (zones1939.py):

- Poland's area is our 1 Sep 1939 border polygon (set S1939-09).
- Every day it is split into three: still Polish (the traced blue), Soviet (the traced brown), and the rest German.
- Where our border and the video's disagree, the strip between them takes the state of its nearest neighbour.

**France** (zones1940.py):

- France's area is our June 1940 polygon (S1940-06), split by the traced olive.
- From 25 Jun 1940 the zone is the exact armistice line from `data/history-demarcation-1940.geojson`, not a trace.

**Cleaning, both scripts:**

- close, then fill holes under 4000 km², then open, then majority smoothing;
- so no holes, no specks, and the coastline is ours.

**Between traced days** each pixel's change time is interpolated with distance transforms (fraction = d_old / (d_old + d_new)),
so the front slides instead of jumping a day at a time.

**Dec 13 fixes (both traces re-run; tracer.py now takes `min_px` and uses its own temp file per run):**

- Poland: the tracer dropped pockets under 400 px, so besieged Varsha, Modlin and the last pockets vanished early; Poland now
  traces with `min_px: 8` (w2_pl_pol.json) and the Polish mask is opened by 3 km, not 5, so Varsha holds to about 27-28 Sep and
  the last pocket (near Kock) to 4 Oct.
- The video flashes pale for a moment when something happens; a day caught in a flash (1 Sep) showed almost no Poland and made
  pixels flicker between sides. Such days (far less Poland than both neighbours) are left out.
- The video's big army numbers leave gaps: holes are filled with the Soviet Union (or Germany, for France) counted as part of
  the area, so the gaps are closed holes; up to 60000 units.
- One way only: Poland only loses ground, the Soviets only gain it, the Germans in France only gain it. Ground the Poles have
  just lost shows pale in the video: it goes to the nearer occupier (Soviets only from 17 Sep).
- France now covers the Low Countries too (Belgium and Luxembourg from S1940-06, the Netherlands from the film's 1929 set),
  since the Germans came through them. Known dates hold where the video's coast is off ours: Luxembourg 10 May, the
  Netherlands 15 May, Belgium 28 May, the Channel coast north of the Somme after Dunkirk (4 Jun). Thin 'Allied' strips between
  the German area and the sea, specks of it against the German area, and thin German slivers along the old border are dropped;
  the edge smoothing counts only our own ground (it left an Allied rim along the German border).
- The armistice zone was nearly all of France (a 3 degree circle round Paris caught the free zone too). It is now the pieces
  that hold towns known to be in the occupied zone (Paris, Bordeaux, Biarritz, Brest, Strasbourg, Lille, Dijon, Tours) and
  the Atlantic islands: about 56% of France, as it was.
- Checked against known dates: Poland, the Germans at Varsha by 8-9 Sep, the Soviets cross 17 Sep, Varsha till about the
  28th; France, Sedan 13-14 May, the coast 20 May, the Dunkirk pocket to 4 Jun, Paris 14 Jun, the armistice line from 25 Jun.

**How it is drawn (journey.html, zones with 'land'), the same look as the 1915 clip (owner: "like in ww1"):** the occupier's
colour replaces the country's own under the zone mask (Germany's blue-grey, the Soviet Union's green), fine diagonal hatching
fixed to the ground (7 px apart at the zone map's full zoom, fading out when it would be closer than about 3 px), the moving
front as the 1915 one (white halo, dark line) where held land meets occupied land, and a thin line where the Germans and
Soviets meet. The masks sit on the screen, so every map layer draws the same thing. From 'calm' (fr1940: 25 Jun 1940) the
front becomes a thin line, the demarcation line. 'whole' shades a whole country from a date (no clip needs it now).

**Dec 13, after the owner's "no proper border between France and Germany… the occupation part much thicker" and "2 borders by
the Koenigsberg area":**

- The wide war maps (w1940, w1939) had lost Europe's borders: merge_borders.py's view box was the centre ±25°. The full WW2
  border sets are not on hand (film.json here holds only 1929), so `../borders_from_fills.py w1940 w1940fr w1939eu w1939pl
  w1939` redraws each map's borders from its own country fills: alias names folded (Nazi Germany = Germany, …), pieces on
  water skipped, small pieces inside another country's buffer folded into it (the IJsselmeer and Vistula lagoon bits),
  coastlines left off. WW2 clips draw borders stronger (journey.html `bw`).
- The front only showed where the Germans had crossed, since Germany was off the zone grid. Now the encoders mark the home
  country as the occupier from day 0 (Germany as state 1; in 1939 the USSR as state 2 from the Soviet crossing), so the front
  runs along the whole German border at one weight. journey.html's `den` counts cells that join the grid later.
- The false German strip by Lithuania and Koenigsberg: the misfit remap (cells where our border and the video's disagree)
  could copy an off-grid cell (255), which then read as German. It now remaps only from Polish cells (`MIS | ~POL`). Also:
  German ground not joined to Germany and out of reach at 60 km a day goes to the nearer of Poles or Soviets; before 17 Sep
  lost ground stays Polish near neutral ground (Lithuania, Latvia); from 17 Sep a rim of 'German' by the Soviet side goes Soviet.
- The 1939 grid is wider (PX, PB in zones1939.py) so all of Poland is on it (its north-east by Latvia had shown a pale strip).
  The 1940 grid is taller (PY) so all of the Netherlands is on it; zones1940.json carries `off` for journey.html.

**Still to do:** Vilna and its region went from the Soviets to Lithuania on 28 Oct 1939; the zones keep it Soviet.

**Owner's review of the Dec 13 fr1940 render (fix first, next session; the owner is very unhappy: this is the 1915 mistake again):**

- "the horrible, horrendous jumping thing… you just jump from move to move in terms of the Nazis advancing through France."
  The advance must be one smooth, steady flow, never steps from traced day to traced day. Find out why it steps (sparse
  traced days, the interpolation, or the clip's pace over those days) and fix it; check by watching frames a few apart.
- "a thin line between two different Nazi situations [by the Belgium–France border] instead of being one fluid advance."
  Find what draws it (the country border over occupied ground, the German–Soviet style seg2 line, or two change times
  meeting) and make the German advance one area with no line inside it.
- "why isn't it shown that they're in Vichy France? It makes it seem like the Nazis just didn't touch that part of France."
  Show the south as Vichy France, under the Germans' thumb, not as untouched France (for example a label and a lighter
  German tint). Owner: "my point is it made it show as if it was just like an independent France still standing" - it
  must never read as free France: lighter German tint plus a Vichy France label. Fact to keep straight: German troops
  entered the south only on 11 Nov 1942; this clip ends June 1941.

**Owner's review of the Dec 13 pl1939 render (fix next session too):**

- "I don't like how the advance just stops so the Frierdiker Rebbe can leave Otvotsk." The 2-hour car ride on 4 Sep gets
  several seconds, so the clock (and the fronts) freeze. Keep the clock and the advance moving at a steady pace through it.
- "it makes it seem like he left there to flee when it's still within Poland." Otvotsk and Varsha are both in Poland, about
  25 km apart; the caption and the drawn ride must not read as an escape. Propose new caption wording to the owner (only
  approved captions), and do not state why he moved unless a source says so.
  Approved by the owner (Dec 13): "The Nazis invade Poland, and the war begins. Days later the Frierdiker Rebbe moves from
  Otvotsk to nearby Warsaw".
- Owner, Dec 13: "Warsaw", never "Varsha" ("a city name that everyone knows as Warsaw… you apply it too hard"). A city the
  world knows keeps its usual English name. The owner's test: the name chassidim use today when they speak of it in English
  (they say Warsaw, but Otvotsk). Change Varsha to Warsaw in
  every caption and label: journeys/pl1939.py, the map labels (out/w1939.json, w1939pl, w1939eu, m1929eu and the matching
  frames_*.json), zones1915.py, README. Do not switch any other name on this rule without the owner: send the list.
- Owner, Dec 13: on the WW2 maps the country label is "Nazi Germany", not "Germany" (pl1939 and fr1940; the 1929/1930 clips
  keep "Germany").

**Next (owner, Dec 13, left for another session):** show the annexations on their real dates. The border sets
(data/history-ww2-zone-borders.json, history-borders-ww2.topojson) are by month, so a border change sits in the month after
it happened; use the month sets' shapes but switch them on the true date. In these clips: Germany annexes western Poland
(effective 26 Oct 1939), the Soviets annex eastern Poland (1-2 Nov 1939), Vilna to Lithuania (28 Oct 1939); in 1940
Eupen-Malmedy to Germany (18 May), Bessarabia to the Soviets (28 Jun), the Baltic states (3-6 Aug), if the clips reach them.
Check each date against a source before using it.

## The rules for front lines (the owner's words)

- "Your front lines better be done properly man because I remember once you traced them and it was retarded as well as full of
  holes as well as not properly with the coastlines".
- "I didn't say you have to do stills first just do it properly man."

So the zones must:

- follow our coasts and borders exactly;
- have no holes and no specks;
- have a smooth front that moves steadily, never jumping a day at a time.

Check the `_check.jpg` sheets and the rendered clip at full size.

The front itself is drawn as an ordinary border line, the same weight and colour as every other border, and where it runs
along a border of the map's own only the map's line is drawn (the owner, Dec 13: "Why does it have to be darker than everything
else? ... It should just be a regular line border like everything else").

## The owner's standing rules (apply to every clip)

**Talking to the owner:**

- The owner reads on a phone: short, plain messages, no tables.
- Never state guesses as facts. Say what is sourced and what is worked out.
- When the owner says stop, stop. Never suggest contacting people.

**Names:**

- Always write **"Eretz Yisroel"** in full: in messages, commits, file names and READMEs. Never shorten it to "Eretz".
- Use the Jewish names of towns (Varsha, not Warsaw).

**Motion:**

- One continuous shot: no fades, no cuts.
- A steady pace on screen and no fast jumps (the screen-speed clock handles this; see the README).
- Stops he only passes through are not marked as if they mattered ('through' places). The owner on the Eretz Yisroel clip:
  "no need to mark the stops in Europe like they matter he should just pass through them / Same thing with Egypt".

**How names look:**

- No "goofy" highlighting of places: no growing dots, no pulsing labels.
- Names never clip or pop in and out.
- Everything is readable on a phone.

**Captions:**

- Only the approved captions; never add new ones.
- Captions carry no dates (the date is already on top of the screen), except major yomei d'pagra.
- Don't mention efforts to save the Jews of Russia (Brandeis).

**Re-renders:** don't re-render the America clip (us1930) unless asked.

## Security rules (verbatim, still in force)

"Never commit the Apify token, never echo or print it, and don't work around the classifier's denial (it lives only in
$S/.apify_token). Never ask the person to paste a token into chat. Don't work around bot checks or paywalls. Keep face sheets of
crowds and children out of the public repo."

Also keep these out of the repo:

- the owner's videos, and frames or crops of them;
- copyrighted book PDFs and OCR text.

## How to check a clip (do this before saying it is good)

**Contact sheets.** Make sheets at 2 frames a second and look at every one:
`ffmpeg -i out/X.mp4 -vf "fps=2,scale=960:-1,tile=3x3" rev/s%02d.jpg`. Look for:

- jumps;
- names that fade out and back in, or that show for under a second;
- a name that disappears for no reason;
- captions over the action;
- the head behind the date or caption box;
- zones with holes, or a front that jumps.

**Speeds.** `python3 -I speed.py out/X_clip.json` gives the head's and the map's px/s. The head should stay at or under about 300 px/s and
nothing should spike.

**Label probes** (in `design/`):

- `node probeq.js 'Name' …` lists when each name is shown, in seconds.
- `node probeb.js 'Name' t …` says what a name runs into at time t.
- `node probet.js 'Name' t …` shows the zoom layout and the final alpha at time t.
- `node probej.js 'Name' zoom` shows the side chosen for the name and its neighbours.
- Set `CLIP=X` before each.

## How names work now (changed in this session; read before touching journey.html)

- **Sides.** Each name's side is chosen once, at the zoom the camera has over it, clear of the route and of more important names.
- **Who shows (changed again after the 1915 render).** A name is on the map for the whole time it is in or near the picture,
  or not at all (`labelTimeline()` in journey.html): it shows through a stretch of frames (from when it comes within 300 px of
  the picture until it leaves) only if, in every frame of it in which it is on screen, it is within its zooms (a town down to
  1/1.25 of its own) and clear of the names already placed. More important kinds are placed first (stops, then countries,
  then marks, then towns, then regions). So no name comes or goes on screen when the camera stops, turns or zooms (the owner:
  names must already be there when the camera reaches them). Each country's name has one version for the whole clip (the
  map the camera spends most of the clip on), so it never cross-fades.
- **Stops.** His stops and the stations he passes are on the map from the start (the owner disliked stops appearing only as
  he reaches them).
- **Towns by date.** A town is named only from when it became a place worth naming (journey.py `TOWN_FROM`, with sources;
  the owner's example: Nevel only from the 1920s). For fr1940, Vichy (a rank-1 town on w1940 and one of his stops) mattered
  only from June-July 1940: decide with the owner whether it is on the map from the start of that clip.
- **Screen zones.** No name fades on screen, for any reason (the owner, twice). At the screen edge names slide out with the
  map; the date box (its text's own size) and the caption box count like the edge: a name may pass under them while the map
  slides along (a stop up to 2.5 s, other names 1.25 s), else it is not on the map for that stretch. probeout.js lists any
  fade on screen and every pass under the date or caption; expect no fades. Keep the camera still while a caption is up.
- **Crowded stops.** A stop that cannot have room for its whole time on screen is still named where it has room,
  coming and going over half a second. Owner, Dec 12 (option 2): they come in once as the camera closes in on arrival and
  go once at the last pull-back, so the camera never pulls back mid-tour. il1929 is done that way (README); `why.js`
  says why a name is off at given moments (zoom, date or caption, which shown name it hits).
- **Small stops.** A stop that is no major town ('small' in the itinerary, Orel in 1915) is drawn like a town.

## Known pitfalls

- **Holds inside a stay.** They go in `holds` (date, seconds). A long stretch at a set pace goes in `spans`
  (from, to, seconds). The invasion spans are already set: 14 s each.
- **The zones overlay.** It is drawn on the layer named in `zones.layer` (w1939pl / w1940fr), so it is only seen where that
  sharper layer shows.
- **The page needs the zones.** It fails to load a clip whose `zones` bin is missing, so run the zone script first.
- **Rebuilding a map** (not needed unless a map must change): `bash build_canvas.sh NAME`, then
  `python3 -I match_detail.py PARENT NAME` for a layer. This needs:
  - `../film/film.json`, built by `work/video/film/build_film.py` (see its README);
  - DEM tiles that `base.py` downloads.
- **Captions** are matched by date ranges in the itinerary. Moving a leg can move a caption off its event, so check the
  caption timing on the contact sheets.

## Git

- Repo: yechezkelbinstok-dev/shluchim. Branch: `claude/bold-albattani-aqfnj9`. Push only there, and never open a PR.
- Before every push run:
  - `git remote set-url origin https://github.com/yechezkelbinstok-dev/shluchim`
  - `git fetch -q origin claude/bold-albattani-aqfnj9 && git merge -q --no-edit FETCH_HEAD`
  - `git push -q -u origin claude/bold-albattani-aqfnj9`
- No model names in commits.
