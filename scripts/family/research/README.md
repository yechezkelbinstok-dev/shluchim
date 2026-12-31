# Working files behind teshuros.txt and fixes.txt

- `facts/` one file per batch: `01`–`08` from teshuros, `fix1`–`fix6` corrections (`.add` = lines added by hand to a generated file). Notation: see `../teshuros.py`.
- `box/` rows and overrides that `tools/boxgen.py` turns into `facts/fix1.txt` and `facts/fix3.txt`.
- `pairs.ok` people who stood twice and were joined, `pairs.no` left apart.
- `tools/` the scripts used. `#N` everywhere is a person's place in `web/data/family.json` as of commit 9418d1b3.
