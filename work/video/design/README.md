# Still-frame designs (Dec 11)

Second direction after the owner's review of the first designs ("too AI"): flat clean base (land one neutral, sea one blue),
solid fills only for the states that matter, solid borders, terrain only on steep ground, a handful of chosen names per frame,
one accent colour for the story (a dot and a solid line; earlier legs lighter), dates under visited cities, and a solid bottom
band with the date on the left and the caption on the right. No grain, vignette, glows, dashes, kicker or rules.
Build: `python3 design.py frames.json` (projects a frame into pixels and samples Natural Earth's SR_HR shaded relief, which
is not in the repo), then `node shoot2.js o1_birth a3_chicago` renders `design2.html`.
