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
