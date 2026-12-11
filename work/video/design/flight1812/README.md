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
