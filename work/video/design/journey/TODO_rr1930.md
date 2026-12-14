# rr1930: to fix next (owner, Dec 14, on the render sent Dec 14)

1. The Tel Aviv crowd (Tel Aviv, Yaffo, Bnei Brak, Petach Tikva, Mikveh Yisroel) is comically small while the camera is
   on the rest of Eretz Yisroel (screenshot: next to Lod and Rechovos at full size). Cause: rr1930 'name_scale' shrinks
   that box to full size only at zoom 90, so at zoom ~38 it is at ~0.4.
2. Eretz Yisroel names do a weird shrinking thing (they grow and shrink with the zoom). Cause: the same 'name_scale'
   entries for Eretz Yisroel (zref 90 and 38). Likely fix: drop name_scale in Eretz Yisroel, names at one steady size,
   and find another way to fit the Tel Aviv crowd (without any name fading in or out on screen).
   Keep the America name_scale only if it does not look the same way there; check.
3. Rome and Yugoslavia still clip in (fade while on the picture) in the Europe stretch after Eretz Yisroel. probeany.js
   said "none", so the check itself has a hole. Build a check from what is actually drawn each frame (every name drawn
   with alpha between 0 and 1 while any part is on the picture), not from the label timeline.
4. The dotted ship routes crawl back and forth along the line as the camera moves and zooms (goofy, worst once he is in
   America). The dashes must stay still on the map.
5. The Egypt border at Rafah (about 0:24-0:30) stops short of the coast and ends in a small T (a stub up, a stub left)
   (owner's screenshot, Dec 14). Find the broken border data; check every border on the map for loose ends like it.
6. Every name keeps one steady size, America too. Now the East-coast names grow on the approach (117-123 s), shrink and
   grow with the zoom (140-143 s, 165-174 s, 193-197 s), and sit tiny next to normal-size Midwest names (143-151 s).
7. Country names go in the middle of their country; if that is off screen, no name (owner, Dec 14, on CANADA placed at
   Toronto, 103-113 s). Same for UNITED STATES, now in Kentucky/Indiana (141-171 s). Where the middle is on screen the
   name must be there: LATVIA, POLAND, GERMANY, USSR are missing at 0-5 s and 213-227 s (only LITHUANIA shows).
8. Opening caption breaks as "...for Eretz Yisroel. In / Berlin the Rebbe joins him..."; break after "Yisroel.".
9. The route runs over names: LITHUANIA (3-5 s, 213-227 s), CZECHOSLOVAKIA with his dot on it (7 s), AUSTRIA (8 s),
   Battir (33-34 s).
10. The route runs behind the date text (173-191 s, the New York State loop through "15 June 1930") and behind the
    caption (220-227 s, the Berlin line through "He").
11. Name fades by the date/caption seen in the frames: Frankfurt 5 s, Paris 9 s, Athens, Naples, Brindisi, Rome,
    YUGOSLAVIA 86-92 s, Charleston 149-150 s, Montreal 197 s, FRANCE and ROMANIA 214-215 s. drawcheck.js finds 279 name
    fades or size changes on screen in all (out/drawcheck_rr1930.txt).
