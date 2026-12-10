# Batch r9-03 (Dec 10): Chabadpedia articles on Lod, Kfar Chabad and their institutions, read through its API with
# Firecrawl (owner, Dec 10, allowed it in .claude/settings.json). Owner: "PLEASE JUST CLOSE THE DAMN GAP".
#   python3 -I work/founding-years/hamichlol/r9_03.py  -> work/founding-years/batches/r9-03.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, keep, who, listed, dump

CP = 'https://chabadpedia.co.il/wiki/'
R = "(read Dec 10 through its API with Firecrawl, the line checked in the article's text)"
B = dict([
    e('119352', 1949, 'stated', CP + '%D7%AA%D7%9C%D7%9E%D7%95%D7%93_%D7%AA%D7%95%D7%A8%D7%94_%D7%97%D7%91%22%D7%93_%D7%9C%D7%95%D7%93', 'medium',
      "Chabadpedia, 'תלמוד תורה חב\"ד לוד' " + R + ": 'תלמוד תורה חב\"ד לוד הוקם בשנת תש\"ט, על ידי ר' זושא וילימובסקי ונוהל "
      "על ידי הנהלת ישיבת תומכי תמימים לוד' (Lod's Chabad Talmud Torah was set up in 5709, 1948-49, by Reb Zusha "
      "Wilimovsky, run by the Tomchei Tmimim yeshiva's board). This listing is Lod's Talmud Torah, in Shikun Chabad. " +
      listed('119352') + " MEDIUM (an encyclopedia article).", [who('Rabbi Zusha Wilimovsky', 'founder', 1949)],
      hebrewYear=5709),
    e('119353', 1949, 'stated', CP + '%D7%AA%D7%9C%D7%9E%D7%95%D7%93_%D7%AA%D7%95%D7%A8%D7%94_%D7%9B%D7%A4%D7%A8_%D7%97%D7%91%22%D7%93', 'medium',
      "Chabadpedia, 'תלמוד תורה כפר חב\"ד' " + R + ": 'המוסד נפתח עם ייסוד הכפר בשנת תש\"ט' (the institution opened with the "
      "village's founding in 5709, 1949). This listing is Kfar Chabad's Talmud Torah (Rabbi Dovid Friedman); the "
      "village's later ones are Oholei Torah (5733) and Beit Lubavitch (5772). " + listed('119353') +
      " MEDIUM (an encyclopedia article).", hebrewYear=5709),
    e('119636', 1952, 'stated', CP + '%D7%A0%D7%A9%D7%99_%D7%97%D7%91%22%D7%93', 'medium',
      "Chabadpedia, 'נשי חב\"ד' " + R + ": 'בג' דחול המועד סוכות תשי\"ג אירגן ר' זושא וילימובסקי יו\"ר נשי חב\"ד, כינוס הארצי - "
      "נשי ובנות חב\"ד בכפר חב\"ד, בו נבחר ועד נשי חב\"ד ונוסד הארגון באופן רשמי' (on the third day of Chol Hamoed Sukkot "
      "5713, 6 Oct 1952, Reb Zusha Wilimovsky, its chairman, held the national gathering of N'shei U'bnos Chabad in Kfar "
      "Chabad, where its committee was elected and the organization was officially founded). This listing is the "
      "Israeli organization, in Kfar Chabad (the worldwide one dates from 5712 in New York). " + listed('119636') +
      " MEDIUM (an encyclopedia article with the date).", [who('Rabbi Zusha Wilimovsky', 'founder', 1952)],
      hebrewYear=5713, hebrewDate='17 Tishrei 5713', date='1952-10-06'),
])

if __name__ == '__main__':
    dump(B, 'work/founding-years/batches/r9-03.json')
