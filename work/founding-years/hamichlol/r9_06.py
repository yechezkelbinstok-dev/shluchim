# Batch r9-06 (Dec 11): two Moroccan listings dated from the owner's copy of "תולדות חב"ד במרוקו" (Rabbi Shneur Zalman
# Berger, 5777; Otzar HaChochma book 646616), OCR'd here, quotes checked against the page images. Page numbers are the
# book's printed ones.
#   python3 -I work/founding-years/hamichlol/r9_06.py  -> work/founding-years/batches/r9-06.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, who, listed, dump

BOOK = "\"תולדות חב\"ד במרוקו\" (Rabbi Shneur Zalman Berger, Cheshvan 5777; read Dec 11 from the owner's copy, Otzar HaChochma)"
SRC = 'https://tablet.otzar.org/#/b/646616'
B = dict([
    e('119545', 1952, 'stated', SRC, 'low',
      BOOK + ", ch. 57, p. 374: Rabbi Shlomo Matusof's budget notebook of the network's towns and villages has "
      "'מאראקעש' among the places added between Kislev and Tammuz 5712 (Dec 1951-Jul 1952), and 'מאראקש' is no. 6 of its "
      "list of 69 (Av 5712 to Jan 1953). Ch. 9 (pp. 87-94): at first Chabad's few institutions there were run through "
      "Rabbi Raphael Ben Shimol; Rabbi Mordechai Blinov came as a permanent shliach at the start of 5721 and founded a "
      "yeshiva and the 'תלמוד תורה אהלי יוסף יצחק במרקש'; after his expulsion (Nissan 5721) Rabbi Makhlouf Crispin ran "
      "the institutions until 5725; teachers are still listed in 1962-63 (p. 410). This listing is Marrakech's Lubavitch "
      "Talmud Torah; that today's is the same school, unbroken since 5712, is not stated. " + listed('119545') +
      " LOW (the network's start in the city; the Talmud Torah by name only from 5721).", hebrewYear=5712),
    e('119533', 1964, 'stated', SRC, 'low',
      BOOK + ", ch. 16, p. 139: 'בשנת תשכ\"ד נוסד בית מדרש לשוחטים בהנהלת הרב איידלמן ... יחד עם הרב שלמה מטוסוב הקים את "
      "בית המדרש' (in 5724 a beis medrash for shochtim was founded under Rabbi Eidelman, with Rabbi Matusof; the shochet "
      "Rabbi Avraham Maman taught it, about 20 students at first); p. 140, a photo caption: 'בית מדרש לרבנים בשנת תשמ\"ג "
      "... הרב שלום איידלמן מנהל בית מדרש לרבנים'. This listing is the Beth Midrach LaRabanim VelaShochatin VelaSofrim "
      "that Rabbi Eidelman formed (chabad.org News, 2023); its shochtim part dates from 5724, the rabbis' part is shown "
      "by 5743. " + listed('119533') + " LOW (the year of its earliest dated part).",
      [who('Rabbi Sholom Eidelman', 'founder', 1964)], hebrewYear=5724),
])

if __name__ == '__main__':
    dump(B, 'work/founding-years/batches/r9-06.json')
