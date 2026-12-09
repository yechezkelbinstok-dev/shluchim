# Batch w-01 (Dec 9): the world outside the US, Canada and Israel, after the owner's "WHY IS YOUR PROGRESS SO SHIT ...
# FIND ANYTHING". Firecrawl research agents over each country's untouched listings, every quote they returned read
# again on its page before use; plus what was found by hand.
#   python3 -I work/founding-years/world/w01.py  -> work/founding-years/batches/w-01.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, rng, keep, who, listed, dump, F

DER = 'https://derher.org/wp-content/uploads/61-Tishrei-5778-05.pdf'
DER_N = (f"A Chassidisher Derher, Tishrei 5778, 'The Building of an Empire – Chabad's Revolution in Morocco' ({DER}, "
         "based on Toldos Chabad B'Morocco) " + F + ": 'Within a few months, by the beginning of Sivan 5710, Reb Michoel "
         "was in Meknes, Morocco' (Sivan 5710 is May-June 1950); 'As soon as he arrived, he went about establishing a "
         "yeshiva, with the help of Harav Baruch Toledano'; 'the central yeshivos and schools in the big cities, like "
         "Casablanca and Meknes'.")

B = dict([
    e('119549', 1950, 'stated', DER, 'low',
      DER_N + " Taken to be where this Talmud Torah began: Lubavitch's schools in Meknes, the first in Morocco, date "
      "from Rabbi Michoel Lipsker's arrival. " + listed('119549') + " LOW (the article does not name this Talmud Torah; "
      "continuity to the 2004 listing is assumed).", [who('Rabbi Michoel Lipsker', 'founder', 1950)], hebrewYear=5710),
    e('119546', 1950, 'stated', DER, 'low',
      DER_N + " Lubavitch in Meknes begins with Rabbi Michoel Lipsker's arrival. " + listed('119546') +
      " LOW (the article does not name a Beth Habad; continuity to the 2004 listing is assumed).",
      [who('Rabbi Michoel Lipsker', 'founder', 1950)], hebrewYear=5710),
])
dump(B, 'work/founding-years/batches/w-01.json')
