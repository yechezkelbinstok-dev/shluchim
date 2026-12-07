# therebbesimpact.com years as Merkos's (Dec 7)

Owner, Dec 7: "therebbes impact is takeh sourced form merkoz when it says from merkoz high or whatever so use that when
there isn't currently a better source". The site's record card shows "Source: Merkos L'Inyonei Chinuch" for every
'Chabad Center' and 'Shliach / Emissary' record (its function M(): slug shluchim/shliach → Merkos, unless the record's
dataset is "Chabad RARA") and the record's own "Confidence" (all the ones read so far: high).

1. `node work/founding-years/therebbesimpact-capture.mjs .cache/therebbesimpact` (the site's bulk records)
2. `python3 -I match.py cands.json`: listings with nothing better (open, fallback, LOW from the listing date or IRS,
   the six interim TRI LOWs, ranges) and the records near them.
3. `node detail.mjs cand-ids.json details.json`: each candidate record's detail (confidence, dataset), slowly, through
   the site's own page function (ids as UUIDs).
4. `python3 -I decide.py`: a center record whose distinctive name words are the listing's (two or more, or one within
   3 km), or else the director's own couple record (first name and surname) when he has only that one center; the
   record's confidence high and not RARA; not after a LOW's listing/IRS year (it existed by then), inside a range.
5. `python3 -I apply.py`: year, how 'list', confidence 'medium', source therebbesimpact.com, the old note kept after
   "Before:".
The scripts were run from the session's scratchpad: their paths (D = ...) point there; change them to rerun.
