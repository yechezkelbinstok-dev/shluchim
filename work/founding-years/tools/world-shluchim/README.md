# The Rebbe's Impact, matched again outside Eretz Yisroel (Dec 23, batch world-01)

The owner (Dec 23): match The Rebbe's Impact to the current listings more carefully, for France, South America and Russia above all,
including the obvious one-to-one case (one place on the site, one listing). Run from the repo root, SCRATCH holding `cache/resp-1..3.txt`
(the site's `_serverFn` responses, captured with `../tri-merkos`'s method):

1. `python3 -I prep.py SCRATCH`: all 9,382 records (6,231 couple, 3,151 center), and the 733 weakly dated listings outside Eretz Yisroel
   (low from a listing, fallback, by2004, batch, open, range).
2. `python3 -I match.py SCRATCH`: each listing's candidate records: center records near it with its name words (arrondissement numbers
   count: Paris 13, Marseille 5eme), and its own director's couple record (first name and surname by consonant skeleton, nicknames
   folded) within 60 km or naming its place, with every other listing of that couple.
3. `python3 -I decide.py SCRATCH`: the rules below; `python3 -I dshow.py SCRATCH FRA use` shows them.
4. `python3 -I build.py SCRATCH . > ../../batches/world-01.json`: the hand decisions (SKIP, USE, EXTRA) and the notes.

Rules: a center record only with the same name words and kind (a school's record doesn't date a house), within 15 km, and only when no
other listing in town has the same name, unless the record's exact title picks one (Ste-Geneviève-des-Bois). A couple record only for a
house (not a school, preschool, mikvah, camp, kollel), naming the listing's town or within 2 km; not when that record already dates
another listing; not when another house of theirs nearby is undated or dated within three years of it (the record may be that one's);
not 5+ years before a 2005+ listing year (the Dec 7 rule); never after what we know (on chabad.org by 2004, a listing year, a range's
"by"), never before a range's "after", never 2026. Notes name the record, its kind, the doubts, and end "Before: " with the old note.
