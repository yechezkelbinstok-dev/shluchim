# The yichus from Geni

What these do: walk up from the people our tree already has, on Geni, and bring back their ancestors.
Only up — parents, then their parents. Nobody sideways, no children but the line itself. Public profiles only.

- `walk2.py` — asks Geni (the app "Lubavitch Family Tree"), 50 people a request, one request every 10.5 seconds, and keeps
  everything in the scratchpad: `state.json`. The key is read from a file outside the project and never written here.
- `write.py` — the walk turned into `ancestors.json`: the people, and who is whose parent.
- `clean.py` — throws out what can't be: a parent younger than the child, a lifetime that can't be, holes that Geni marks
  itself ("Missing 2 Generations"), entries with no real name at the end of a line, and anything new from before about 1450,
  where Geni is mostly guesswork.
- `mk.py` — writes `scripts/family/yichus.txt`, which the build reads like teshuros.txt and fixes.txt. It keeps our own
  spelling of a family name all the way up a line, so nobody here is re-spelt Landau for Landa.
- `chain.py` — prints the line from one of ours up to a big name, to read it over.

The raw walk (`state.json`, about 23,000 people) stays out of the project. What goes in is `yichus.txt`: only the ancestors
of people this tree already had.
