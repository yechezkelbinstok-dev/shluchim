# Clip: the flight from Napoleon, 1812 (work in progress)
World canvas `w1812` in ../frames.json (3460x2160, 2.2 px/km, Courland to Tambov); the camera moves over it.
- Russia's legal border of 1812 is rebuilt: Cliopatria's 1812 slice cuts Napoleon's conquest out of Russia as "First French Empire"
  and keeps Bessarabia apart; both are put back into Russia; its "Confederation of the Rhine" over East Prussia is Prussia.
- French-held land, day by day: traced from the owner's 4K "Napoleonic Wars Every Day with Army Sizes" (the blue bloc colour,
  Duchy of Warsaw's lighter blue left out), kept inside Russia's legal border, pixel steps lightly rounded (Chaikin x2).
  Note: on 7 Aug the video still shows Minsk and Mogilev Russian, though Davout took them in July.
- Napoleon's headquarters by date (Kovno 24 Jun ... Moscow 14 Sep - 19 Oct ... Smorgon 5 Dec, where he left the army).
- The route: data/veyadata route azr1812 (16 stops with dates; Igros Kodesh of the Mitteler Rebbe, letter 8, and others).
- Captions: work/history/captions.py, steps of vey-route-azr1812 and vey-e4205.
Build: python3 -I anim1812.py (needs ../video/french_1812.json from tools/tracer.py with n1812.json), then
`node render_flight.js out/flight1812.mp4 4`. Stills: `node shootf.js 1 6 11`.

## First full render (Dec 11)
`flight1812.mp4` (51 s, 1080p50, CRF 23). Rendered by `render_flight.js` with 4 workers in about 2 minutes.
- The French area is the video's own (traced with work/history/video_trace/tracer.py, configs n1812.json and n1812b.json; the
  second pass keeps thin parts). Before 25 June the video colours Russia in the French bloc's blue (allied since Tilsit), so
  those days count as nothing held. Holes (the video's army-size numbers and lakes) are filled.
- The video draws the advance beyond Smolensk as a thin strip along the Moscow road, too thin to trace; it is drawn as a narrow
  band (13 km each side) along the road, out to the army's reach that day (dates in anim1812.py), and back on the retreat.
- Camera: frames the leg in progress and the stop before it, smoothed (0.7 s); always inside the world picture.

## Second version (Dec 11, night): hand-drawn, smooth, on the roads
- French-held land: drawn by hand from known positions (work/history/held_1812.json), not from the video. In between the
  drawn shapes, each point of land gets the moment the edge reaches it, in proportion to where it lies between the two drawn
  edges, so the edge travels from one drawn position to the next (no swelling bubbles, no holes). Worked out every 1/8 day.
- The strip along the Moscow road tapers (broad around Smolensk, narrow toward Moscow, the city a small bulge); its head is the
  column itself and the land around fills out over four days after the army passes (so Smolensk is not taken before the
  battle of 16-18 Aug).
- The route follows the roads of the 1820s (data/roads_1820s; roads.py). No road in the data for Vladimir-Ryazan (the only one
  runs through Moscow, French-held then), Yelets-Livny and Pena-Haditch: those three legs are plain arcs.
- 60 fps; while the Rebbe is in Pena the camera pulls back to show the retreat; the last caption says "on the road".

## Third version (Dec 12): one clock, always ahead, roads everywhere
- One continuous clock drives everything (monotone cubic through dated keyframes): the French area, the Rebbe's position
  and the camera move together. It pauses only as he leaves Liadi and at the histalkus. No stops at towns: he keeps going,
  the route draws behind him. The army moved without pause except at Vitebsk (28 Jul - 13 Aug), and so does the map.
- He is always ahead of the French: route_timing.py checks every 3 hours of story time that he is not inside or within
  2 km of French-held land (result: 0 moments). The hand keys can carry an hour: Liadi falls the morning of 14 Aug,
  Krasne that afternoon (Neverovsky's stand), after he has left at 07:00.
- The French area cross-fades between its 3-hour steps, so the edge moves smoothly at 60 fps.
- Roads: the 1820s atlas first; where it has no road, or only a detour over 1.15 times today's main road between the same
  towns, today's main road (Natural Earth, data/naturalearth_roads) stands in, since it mostly follows the old tract.
  Every leg now follows a road (Vladimir-Riazan by Gus and Spas-Klepiki, not across the Meshchera marsh). Dead ends where
  a road went into a town and back out are cut; each stop sits on the route.
- Only the main places are named large (Liadi, Smolensk, Vladimir, Kursk, Piena, Haditch); the rest are ordinary towns.
  Names are the Jewish ones (../jewish_names.py), each on a side chosen once, clear of the route and the region names.
- Captions: the invasion; the flight (fades once he is past Moskva); the histalkus only at the end. The date stops at
  24 Teves: when he was buried in Haditch is not known to us.
Files: flight.html (the page), route_timing.py (route, timing, the check), render_flight.js, shootf.js, jumps.py
(frame-to-frame continuity check of a rendered clip).
