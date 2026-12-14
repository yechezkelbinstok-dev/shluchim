# rr1930: to fix next (owner, Dec 14, on the render sent Dec 14)

1. The Tel Aviv crowd (Tel Aviv, Yaffo, Bnei Brak, Petach Tikva, Mikveh Yisroel) is comically small while the camera is
   on the rest of Eretz Yisroel (screenshot: next to Lod and Rechovos at full size). Cause: rr1930 'name_scale' shrinks
   that box to full size only at zoom 90, so at zoom ~38 it is at ~0.4.
2. Eretz Yisroel names do a weird shrinking thing (they grow and shrink with the zoom). Cause: the same 'name_scale'
   entries for Eretz Yisroel (zref 90 and 38). Likely fix: drop name_scale in Eretz Yisroel, names at one steady size,
   and find another way to fit the Tel Aviv crowd (without any name fading in or out on screen).
   Keep the America name_scale only if it does not look the same way there; check.
