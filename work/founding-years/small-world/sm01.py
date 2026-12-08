# Batch sm-01 (Dec 8): the small territories (owner, Dec 8: "go through all the small territories that have low
# research, because collectively they're probably smaller than some of the big territories ... get some of the small
# hitters out of the way"). The worklist is list.json: the 143 listings with no entry in shetachim/countries of 10 dots
# or fewer outside the US, Canada, Israel, France and the UK (and the extra dots there). Every chabad.org listing gets
# an entry; an extra dot gets one only when a source dates or bounds it.
#   python3 -I work/founding-years/small-world/sm01.py  -> work/founding-years/batches/sm-01.json
import json
from collections import Counter
from urllib.parse import quote

FY = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json'))
BAD = LD['unusable']
L = {r['id']: r for r in json.load(open('work/founding-years/small-world/list.json'))}
F = "(read Dec 8 through Firecrawl, the quote checked on the page)"
P = "(read Dec 8, plain fetch, the quote checked on the page)"
E = "(read Dec 8 through Firecrawl; the quote was checked on the page when it was read)"


def cp(title):
    return 'https://chabadpedia.co.il/wiki/' + quote(title.replace(' ', '_'), safe='_()\'')


CP = "Chabadpedia (the Chabad wiki encyclopedia), the article on "


def ch(pid, slug):
    return f'https://crownheights.info/{slug}/{pid}/'


def cdo(aid):
    return f'https://www.chabad.org/news/article_cdo/aid/{aid}'


def e(i, year, how, source, conf, note, people=None, **kw):
    r = L[i]
    old = FY.get(i)
    if old and old.get('note'):
        note = note + f" Was {old.get('year') or 'no year'} {old.get('confidence')}. Earlier note: " + old['note']
    sh = r['shetach'] if r['shetach'] != '(none)' else None
    d = {'name': r['name'], 'city': r['city'], 'shetach': sh, 'year': year, 'how': how, 'source': source,
         'confidence': conf, 'note': note}
    d.update(kw)
    d['people'] = people or (old or {}).get('people') or []
    return i, d


def listed(day):
    y, m, dd = day.split('-')
    mon = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m) - 1]
    return f"Its chabad.org listing went up on {mon} {int(dd)} {y} (chabad.org's own record), so it existed by then."


FIRST = ("Its chabad.org listing is in the first online directory (listings published July 22 2004), so it existed by "
         "then.")
BY2004 = (" By-2004 category (owner, Dec 8: \"the by 2004 should be its own category ... of basically that situation\"; "
          "\"by 2004 for the listing situation is never, ever ... considered enough to be finalized ... It's not even "
          "low\"): the only bound is that chabad.org listed it in 2004 (its first online directory went up July 22 2004), "
          "so it is kept apart, with no year, until a real source turns up.")


def by2004(i, note='', **kw):
    return e(i, None, 'range', f'https://www.chabad.org/jewish-centers/{i}', 'by2004',
             'No start year found. ' + ((note + ' ') if note else '') + FIRST + BY2004, by=2004, **kw)


def rng(i, source, note, people=None, **kw):
    return e(i, None, 'range', source, 'range', 'No start year found. ' + note, people, **kw)


def fallback(i, note=''):
    day = L[i]['listed']
    n = ((note + ' ') if note else '') + listed(day) + (
        " Fallback category (owner, Nov 15: \"the fallback is meant to be only applied once the research is done and we "
        "haven't found anything ... for now they should be in their seperate category of being from the chabad.org "
        "fallback\"): no source found for its start yet, so no year; the date its chabad.org listing went up is kept in "
        f"'listed' ({day}), for when the research is finished.")
    return e(i, None, 'listing', f'https://www.chabad.org/jewish-centers/{i}', 'fallback', n, listed=day)


def batch(i, note=''):
    day = L[i]['listed']
    n = (((note + ' ') if note else '') + f"Its chabad.org listing date ({day}) is an upload date, not an opening: "
         f"{BAD[i]['why']}. So it is never to be used as a year, not even at the end (owner, Dec 8: batch uploads in "
         "their own category). No other source found yet.")
    return e(i, None, 'listing', f'https://www.chabad.org/jewish-centers/{i}', 'batch', n, listed=day)


def auto(i, note=''):
    """No source: by2004 for the first directory, batch for an unusable listing date, else fallback."""
    if L[i]['listed'] == '2004-07-22':
        return by2004(i, note)
    if i in BAD:
        return batch(i, note)
    return fallback(i, note)


def who(name, role='founder', frm=None):
    d = {'name': name, 'role': role}
    if frm:
        d['from'] = str(frm)
    return d


MAROC = "A branch of Chabad Lubavitch au Maroc (117865, Casablanca, 1950); no year for this branch."
RIGA = "A department of Chabad of Latvia in Riga; no year for it."
TASH = ("A department of Chabad in Tashkent; the Jewish Community of Tashkent (119080) is dated 1990 from Rabbi Abba "
        "Dovid Gurevitch's arrival; no year for this department.")
KISH = ("A department of Chabad Lubavitch of Moldova (117940, dated 1989 from Rabbi Zalman Abelsky's arrival); no year "
        "for this department.")
BKK = ("A department of the Jewish Community of Thailand (117964, dated 1993 from Rabbi Yosef Kantor's arrival); no "
       "year for this department.")
GENEVA = "A department of Chabad in Geneva (Chêne-Bougeries); no year for it."
MARTINIQUE = cdo(1117303)
CARIB = cdo(2598706)
CARIB_N = (f"Chabad.org News, 28 May 2014, 'Caribbean Islands Offer Sand, Sea—and Full Access to Jewish Services' "
           f"({CARIB}) {F}")

B = dict([
    # ---------------- years from sources ----------------
    e('1112440', 2010, 'news', MARTINIQUE, 'high',
      f"Chabad.org News, 8 Feb 2010, 'Chabad House Opens in Martinique' {F}: 'The Nemnis, who formally opened the Chabad "
      "House just last month, arrived in 2003' (Rabbi Moshe and Simcha Nemni), so the opening was January 2010; before "
      "that they had set up a preschool on the synagogue's grounds. " + listed('2010-02-02') + " HIGH (a report of the "
      f"time). Other dates: {CARIB_N} says 'The following year [2009], Rabbi Moshe and Simcha Nemni founded "
      "Chabad-Lubavitch of Martinique'; the couple's 2003 arrival was work in the island's community, not yet this "
      "Chabad house. The Kinus 5787 roll call's 2024 for Martinique is the new emissaries: CrownHeights.info, 4 Dec 2024 "
      "(889580, plain fetch, checked) lists 'Rabbi Reuven and Chaya Naparstek at Chabad-Lubavitch of Martinique' among "
      "the new centers and couples.",
      [who('Rabbi Moshe Nemni', 'founder', 2010), who('Simcha Nemni', 'founder', 2010),
       who('Rabbi Reuven Naparstek', 'director', 2024)], date='2010-01'),
    e('117785', 1980, 'stated', cp('יעקב בידרמן'), 'medium',
      f"{CP}Rabbi Yaakov Biderman {F}: 'בשנת תש\"מ, כשנה לאחר נישואיו, נקרא הרב בידרמן לחדר מזכירו של הרבי ... שם נאמר "
      "לו כי נבחר לשמש כשליח הרבי לאוסטריה. כשבועיים לאחר מכן יצא שליחות עם רעייתו' (in 5740, about a year after his "
      "wedding, he was called to the Rebbe's secretary ... and told he had been chosen as the Rebbe's emissary to "
      "Austria; about two weeks later he went out with his wife). 5740 is Sept 1979 to Sept 1980. " + FIRST +
      " MEDIUM (one secondary source, a wiki biography).", [who('Rabbi Yaakov Biderman', 'founder', 1980)],
      hebrewYear=5740),
    e('117940', 1989, 'stated', cp('זלמן טוביה אבלסקי'), 'medium',
      f"{CP}Rabbi Zalman Tuvia Abelsky {F}: 'בקיץ תשמ\"ט פנו אליו אנשי עזרת אחים וביקשוהו לנסוע לשליחות לקישינב ומולדובה. "
      "לאחר שהרבי נתן את הסכמתו וברכתו הוא נסע לשם' (in summer 5749 Ezras Achim asked him to go to Kishinev and Moldova; "
      "after the Rebbe gave his consent and blessing he went), and 'בראשית שנת תש\"נ הוא פתח ישיבה' (at the start of 5750 "
      "he opened a yeshiva). Summer 5749 is summer 1989. " + FIRST + " MEDIUM (one secondary source, a wiki biography).",
      [who('Rabbi Zalman Abelsky', 'founder', 1989)], hebrewYear=5749, season='summer'),
    e('117964', 1993, 'stated', cp('יוסף חיים קנטור'), 'medium',
      f"{CP}Rabbi Yosef Chaim Kantor {E}: 'בי\"ד אייר תשנ\"ג הגיע לתאילנד יחד עם זוגתו וייסד בה את בית חב\"ד' (on 14 "
      "Iyar 5753 he came to Thailand with his wife and founded its Chabad house), i.e. 5 May 1993. " + FIRST +
      " MEDIUM (one secondary source, a wiki biography, with a day). The Kinus 5787 roll call also gives 1993 for "
      "Thailand; Thailand's other dated center, Rabbi Nechemya Wilhelm's in Bangkok, is 1995 (Elul 5755).",
      [who('Rabbi Yosef Chaim Kantor', 'founder', 1993)], hebrewYear=5753, date='1993-05'),
    e('118511', 2001, 'stated', cp('שמעון פרוינדליך'), 'medium',
      f"{CP}Rabbi Shimon Freundlich {E}: 'בשנת תשס\"א יצא לפעול בשליחות הרבי בבייג'ינג' (in 5761 he went out to work "
      "as the Rebbe's emissary in Beijing). 5761 is Sept 2000 to Sept 2001. " + FIRST +
      " MEDIUM (one secondary source, a wiki biography).", [who('Rabbi Shimon Freundlich', 'founder', 2001)],
      hebrewYear=5761),
    e('118651', 2004, 'stated', cp('גבריאל הולצברג'), 'medium',
      f"{CP}Rabbi Gavriel Holtzberg {F}: 'בשנת תשס\"ד יצאו הרב גבי ורבקי עם בנם מנחם מענדל לשליחות בעיר מומבאי שבהודו. "
      "בתחילה פתחו בית חב\"ד במבנה קטן' (in 5764 Rabbi Gabi and Rivki went out with their son Menachem Mendel on "
      "shlichus to Mumbai; at first they opened a Chabad house in a small building). 5764 is Sept 2003 to Sept 2004, so "
      "the year is 2003 or 2004 (by our rule the later one, with the Hebrew year kept). " + FIRST + " MEDIUM (one "
      "secondary source, a wiki biography). Later: Rabbi Yisroel and Chaya Kozlovsky took over in 2013 (Chabad.org News, "
      f"13 Nov 2018, {cdo(4196556)}, {F}: 'In 2013, Rabbi Yisroel and Chaya Kozlovsky arrived as the new permanent "
      "directors of Chabad of Mumbai').",
      [who('Rabbi Gavriel Holtzberg', 'founder', 2004), who('Rivka Holtzberg', 'founder', 2004),
       who('Rabbi Yisroel Kozlovsky', 'director', 2013)], hebrewYear=5764),
    e('119080', 1990, 'stated', cp("אבא דוד גורביץ'"), 'medium',
      f"{CP}Rabbi Abba Dovid Gurevitch {F}: 'בשנת תש\"נ יצא בשליחות הרבי לטשקנט בירת אוזבקיסטן' (in 5750 he went out "
      "as the Rebbe's emissary to Tashkent, the capital of Uzbekistan), and 'הקים במקום בית ספר' (set up a school "
      "there). 5750 is Sept 1989 to Sept 1990. " + FIRST + " MEDIUM (one secondary source, a wiki biography).",
      [who('Rabbi Abba Dovid Gurevitch', 'founder', 1990)], hebrewYear=5750),
    e('4088988', 2018, 'news', ch(618101, 'shlichus'), 'high',
      "CrownHeights.info, 12 Jul 2018, 'New Chabad House to Open on the Ivory Coast' (Chabad.org) " + P + ": 'Later "
      "this year the Bensaids will move to Abidjan and establish Chabad of Ivory Coast'. " + listed('2018-08-21') +
      " HIGH (a report of the time; the listing followed the next month).",
      [who('Rabbi Yerachmiel Bensaid', 'founder', 2018)]),
    e('3548711', 2017, 'news', ch(564460, 'shlichus'), 'high',
      "CrownHeights.info, 3 Feb 2017, 'Chabad to Open on the Greek Island of Rhodes' (Lubavitch.com) " + P + ": come "
      "March 2017 the island's Jews will have 'a Chabad center all their own'. " + listed('2017-01-31') +
      " HIGH (a report of the time).", [who('Rabbi Uri Medina', 'founder', 2017)], date='2017-03'),
    e('6664214', 2024, 'news', ch(905425, 'chabad-news'), 'high',
      "CrownHeights.info, 10 Apr 2025, 'New Shluchim To Tanzania – Africa' " + P + ": 'in Tammuz 5784 (July 2024), "
      "they officially launched their full-time shlichus'. " + listed('2024-11-26') + " HIGH (a report within a year, "
      "with the month; the listing agrees). An earlier Chabad presence in Tanzania is mentioned in CrownHeights.info, 12 "
      "Jul 2018 (618101): 'one in Tanzania earlier this year'.",
      [who('Rabbi Shimon Menachem Aziza', 'founder', 2024)], hebrewYear=5784, date='2024-07'),
    e('3710207', 2017, 'news', ch(588449, 'shlichus'), 'high',
      "CrownHeights.info, 16 Aug 2017, 'Chabad Settles on the Shores of Ibiza, Spain' " + P + ": a Chabad house run by "
      "Rabbi Mendel and Rina Baitz 'for the past month', so July 2017. " + listed('2017-10-25') + " HIGH (a report of "
      "the time). Today's director is Rabbi Menachem Mendel Engelsman.",
      [who('Rabbi Mendel Baitz', 'founder', 2017), who('Rina Baitz', 'founder', 2017)], date='2017-07'),
    e('5599244', 2022, 'news', ch(796484, 'chabad-news'), 'high',
      "CrownHeights.info, 16 Nov 2022, 'On the Canary Islands, New Beginnings for an Old Jewish Community' " + P +
      ": the Rosens led High Holiday services in 2022 and are 'moving from Israel just before Chanukah to establish "
      "Chabad of Tenerife'. " + listed('2022-10-25') + " HIGH (a report of the time).",
      [who('Rabbi Noam Rosen', 'founder', 2022)]),
    e('7390615', 2026, 'news', cdo(7515146), 'high',
      f"Chabad.org News, 17 Sept 2026, 'Denmark's Mainland Gets High Holiday Services—and First Jewish Center in "
      f"Decades' {F}: 'Rabbi Levy and Chana Loewenthal opened the doors of Chabad-Lubavitch of Jutland (Jylland) this "
      "past January, Aarhus's first address for living Judaism in decades', so January 2026; before that they lived in "
      "Copenhagen (from winter 2021) and drove to Aarhus for holidays. " + listed('2026-07-09') +
      " HIGH (a report of the time).",
      [who('Rabbi Levy Loewenthal', 'founder', 2026), who('Chana Loewenthal', 'founder', 2026)], date='2026-01'),
    e('6717988', 2025, 'news', ch(914177, 'chabad-news'), 'medium',
      "CrownHeights.info, 6 Jul 2025, 'Chabad Opens on the Dominican Republic's North Coast' (Lubavitch.com) " + P +
      ": 'With the arrival of Rabbi Daniel and Esther Silco and the founding of Chabad of the North Coast three months "
      "ago'; 'Right after they arrived, Chabad hosted a Purim party' (Purim was 14 March 2025). " + listed('2025-01-16') +
      f" But Chabad.org News, 18 Sept 2025, 'Two Island Communities Celebrate First-Ever Rosh Hashanah with Resident "
      f"Rabbis' ({cdo(7044285)}) {F} says 'The Silcos arrived from Israel late last year' (late 2024). MEDIUM (reports "
      "of the time that disagree by a few months; 2025 fits the founding and the listing).",
      [who('Rabbi Daniel Silco', 'founder', 2025), who('Esther Silco', 'founder', 2025)]),
    e('7100073', 2025, 'news', ch(928571, 'chabad-news'), 'high',
      "CrownHeights.info, 30 Nov 2025, 'Jewish Tourists Mark First Shabbat in Sapa as Chabad Center Opens' " + P +
      ": 'Rabbi Akiva and Gitti Sheinberger had arrived in Sapa days earlier to establish the area's first ever Jewish "
      "presence', with the mezuzah 'being affixed on the brand new Chabad House'. " + listed('2025-11-26') +
      " HIGH (a report of the time).",
      [who('Rabbi Akiva Sheinberger', 'founder', 2025), who('Gitti Sheinberger', 'founder', 2025)], date='2025-11'),
    e('6891065', 2023, 'news', ch(832536, 'chabad-news'), 'high',
      "CrownHeights.info, 26 Aug 2023, 'From Pudong – to Phuket, The Greenberg's Restart Their Shlichus In Thailand' " +
      P + ": the Greenbergs 'are moving from Pudong to Phuket, where they have been invited by the local Shliach, Rabbi "
      "Shalom Glitzenshtein, to establish a new Chabad house for the developing local community in Phuket, in addition "
      "to the existing Chabad house which mainly services tourists'. " + listed('2025-05-19') +
      " HIGH (a report of the time).", [who('Rabbi Avraham Greenberg', 'founder', 2023)]),
    e('4542360', 2020, 'news', ch(802332, 'chabad-news'), 'high',
      "CrownHeights.info, 18 Dec 2022, 'A Historic Torah Dedication On The Sunshine Coast' " + P + ": 'Chabad of the "
      "Sunshine Coast was established by Mr. Saul and Beverly Spigler with Chabad of Rural and Regional Australia "
      "(RARA) in early 2020', and 'In early 2022, Rabbi Oshy and Liba Goodman ... moved to the Sunshine Coast as the "
      "Chabad Shluchim'. " + listed('2020-01-07') + " HIGH (the listing, in January 2020, agrees with the report).",
      [who('Saul Spigler', 'founder', 2020), who('Beverly Spigler', 'founder', 2020),
       who('Rabbi Oshy Goodman', 'director', 2022)]),
    e('564778', 2004, 'news', cdo(3774076), 'medium',
      f"Chabad.org News, 3 Sept 2017, 'Seven-Story Thailand Chabad Opens Doors for High Holidays' {F}: 'In the final "
      "few days of 2004, a tsunami ravaged the tranquil island of Phuket ... Within hours, Chabad of Phuket was born "
      "with a singular mission to save lives', and 'As the relief activities wound down, Chabad of Phuket remained'. So "
      "late December 2004. " + listed('2007-09-06') + " MEDIUM (one later report, 13 years on). The 2017 story names "
      "Rabbi Menachem Mendel and Miriam Segal as co-directors; today's listing names Rabbi Sholom Dovber Glitzenstein.",
      date='2004-12'),
    e('118315', 1999, 'news', ch(596355, 'shlichus'), 'medium',
      "CrownHeights.info, 9 Nov 2017, 'Jewish Life Blooms Again in Barcelona After 500 Years' (Lubavitch.com) " + P +
      ": 'Nechama Libersohn ... a nurturing force in the Jewish community here since 1999'; and Chabad.org News, 21 Jul "
      f"2010, 'Barcelona Center Celebrates Jewish Rebirth' ({cdo(1256349)}) {F}: 'a perfect fit for their 11-year-old "
      "operation' (1999). " + FIRST + " MEDIUM (two later reports that agree).",
      [who('Rabbi Dovid Libersohn', 'founder', 1999), who('Nechama Libersohn', 'founder', 1999)]),
    e('2043131', 2013, 'news', CARIB, 'medium',
      f"{CARIB_N}: 'In 2013, Rabbi Berel and Rikal Pewzner moved to Grand Cayman Island'. " + listed('2012-11-19') +
      " MEDIUM (a report a year later; the listing went up in November 2012, before the move, as listings of new "
      "emissaries sometimes do around the Kinus).",
      [who('Rabbi Berel Pewzner', 'founder', 2013), who('Rikal Pewzner', 'founder', 2013)]),
    e('6637186', 2024, 'news', ch(889580, 'chabad-news'), 'high',
      "CrownHeights.info, 4 Dec 2024, 'Chabad Responds to Tragedy by Expanding Global Outreach: 100 New Centers To Be "
      "Established' " + P + ": 'Algarve, Portugal: Along the picturesque coast, a new center will cater to the growing "
      "Jewish community and tourists in southern Portugal'; '\"Opening a Chabad center in Southern Portugal is a dream "
      "come true,\" said Rabbi Menachem Wagner'. " + listed('2024-11-14') + " HIGH (a report of the time).",
      [who('Rabbi Menachem Wagner', 'founder', 2024), who('Chana Wagner', 'founder', 2024)]),
    e('430517', 2006, 'news', ch(2102, 'general'), 'high',
      "CrownHeights.info, 1 May 2006, 'A New Center for Beijing's Jewish Community' (Lubavitch.com) " + P + ": 'Opening "
      "the mikvah within the next few weeks caps off the 10,000 square foot Rohr Family Community Centre', 'the new "
      "heart of Jewish life in Beijing', a $1.8 million building. " + listed('2006-09-27') + " HIGH (a report of the "
      "time). Chabad of Beijing itself (118511) is dated 2001.", [who('Rabbi Shimon Freundlich', 'founder', 2006)]),
    e('4920073', 2020, 'news', ch(716972, 'chabad-news'), 'high',
      "CrownHeights.info, 24 Oct 2020, 'Chabad-Lubavitch Officially Announces Emissary to the United Arab Emirates' " +
      P + ": 'This week marked yet another first when the Chabad-Lubavitch movement announced its appointment of Rabbi "
      "Levi Duchman, the rabbi of the United Arab Emirates, as the Chabad emissary to the UAE.' " +
      listed('2020-10-24') + " HIGH (a report of the time; the listing went up the same day). The Kinus 5787 roll call "
      "also gives 2020. Rabbi Duchman had served as the UAE's rabbi before that; the Abu Dhabi dot "
      "(extra-abu-dhabi) has 2015 from Merkos's records.", [who('Rabbi Levi Duchman', 'founder', 2020)],
      date='2020-10'),
    # ---------------- extra dots with a source ----------------
    e('extra-spain-girona', 2017, 'news', ch(588449, 'shlichus'), 'high',
      "CrownHeights.info, 16 Aug 2017, 'Chabad Settles on the Shores of Ibiza, Spain' " + P + ": 'This year saw the "
      "founding of centers in Girona and now Ibiza'. HIGH (a report of the time). No chabad.org listing of its own.",
      [who('Rabbi Avrohom Rosenberg', 'director')]),
    e('extra-spain-barcelona-call', 2010, 'news', cdo(1256349), 'high',
      f"Chabad.org News, 21 Jul 2010, 'Barcelona Center Celebrates Jewish Rebirth' {F}: 'Call Barcelona Books and "
      "Wines opened in June in time for the bustling summer season', a shop in the Call 'that combines the features of a "
      "Judaica store with a Chabad House', set up by Rabbi Dovid and Nechama Libersohn, by the Generalitat ('state "
      "officials from the Catalina State Hall across the street'). The dot is Chabad's visitor point, Judaica shop and "
      "coffee corner at Carrer de Sant Honorat 9, beside the Generalitat. HIGH (a report of the time). No chabad.org "
      "listing of its own.", [who('Rabbi Dovid Libersohn', 'founder', 2010), who('Nechama Libersohn', 'founder', 2010)],
      date='2010-06'),
    e('extra-cyprus-nicosia', 2019, 'news', ch(674371, 'chabad-news'), 'high',
      "CrownHeights.info, 29 Jul 2019, 'New Shluchim To Join the Team on the Island of Cyprus' " + P + ": 'Rabbi Mendy "
      "Raskin ... will be heading to join the team of shluchim', to 'administer the Chabad House programs in the city "
      "of Nicosia'. HIGH (a report of the time). No chabad.org listing of its own.",
      [who('Rabbi Menachem Mendel Raskin', 'founder', 2019)]),
    e('extra-cyprus-latchi', 2025, 'stated', 'https://chabadlatchi.com/en/about/', 'high',
      "Its own site's About page " + P + ": 'Chabad of Latchi, Cyprus Founded by Rabbi Mendy Lipsker and Mrs. Esty "
      "Lipsker In the year 2025.' HIGH (the center itself). No chabad.org listing of its own.",
      [who('Rabbi Mendy Lipsker', 'founder', 2025), who('Esty Lipsker', 'founder', 2025)]),
    e('extra-montenegro-budva', 2022, 'stated', 'https://chabad-montenegro.com/bud/en/about/', 'high',
      "Its own site's About page " + P + ": 'Chabad of Budva Montenegro Founded by Rabbi Eidelkop in 2022, Rabbi Eliezer "
      "and Rebbetzin Ehrenfeld joined the activities in 2023.' HIGH (the center itself). No chabad.org listing of its own.",
      [who('Rabbi Eidelkop', 'founder', 2022), who('Rabbi Eliezer Ehrenfeld', 'director', 2023)]),
    e('extra-tanzania-zanzibar', 2023, 'stated', 'https://chabadzanzibar.com/en/about/', 'medium',
      "Its own site's About page " + P + ": 'Chabad of Zanzibar Tanzania Founded by Rabbi Mendi Neeman and Mrs. Levana "
      "Neeman In the year 2023.' But Chabad Info's 'Chaim Shlichus' interview of 7 Jul 2023 "
      "(https://chabad.info/shishi-info-magazine/966701/, data/sources/chabad-info-chaim-shlichus.json) has the Neemans "
      "coming for Tishrei 5783 (Sept 2022), and an earlier Chabad house on the island opened by Rabbi Shneur Shmulevitz "
      "some years before (no year). MEDIUM (the center's own year, which an interview puts a few months earlier, and an "
      "earlier house not dated). No chabad.org listing of its own.",
      [who('Rabbi Mendi Neeman', 'founder', 2023), who('Levana Neeman', 'founder', 2023)]),
    e('extra-hungary-budapest-castle', 2018, 'stated', 'https://zsido.com/bemutatkozas/zsinagogaink-kozossegeink/', 'high',
      "EMIH's own page of its synagogues " + P + ": 'Budavári Zsinagóga ... melyet eredetileg a XIV. század végén "
      "alakítottak ki, majd mintegy 400 év után, 2018. szeptember 6-án avatott újra az EMIH' (built at the end of the "
      "14th century, rededicated by EMIH on 6 September 2018, after about 400 years). HIGH (the organization itself, "
      "with a day). No chabad.org listing of its own.", [who('Rabbi Asher Faith', 'rabbi')], date='2018-09'),
    e('extra-hungary-budapest-zsilip', 2019, 'news',
      'https://kibic.hu/2019/09/17/megnyilik-a-zsilip-kozossegi-kozpont-az-ujlipotvarosban/', 'medium',
      "Kibic Magazin, 17 Sept 2019, 'Megnyílik a Zsilip Közösségi Központ az Újlipótvárosban' " + P + ": 'Az Újpesti "
      "rakparton lévő Zsilip központ és zsinagóga az eredeti tervek szerint 2017-ben nyílt volna meg. A Zsilip rabbija "
      "Glitzenstein Sámuel ... idén őszre jósolta a központ megnyitását, amelyre szeptember 22-én fog sor kerülni' (the "
      "Zsilip centre and synagogue was first meant to open in 2017; its rabbi Shmuel Glitzenstein ... the opening will "
      "take place on 22 September). But EMIH's own page (https://emih.org/hitelet/zsinagoga/zsilip, " + P + ") says 'A "
      "Zsilip Zsidó Közösségi Központ 2020-ban nyitotta meg kapuit' (opened its doors in 2020), and Neokohn headlined "
      "'Megnyílt a Zsilip' on 6 Sept 2021 (seen in search results, not read); its own site speaks of the centre 'a "
      "teljes megújulását követően' (after its full renewal). MEDIUM (sources disagree; 2019 is "
      "the first opening reported at the time). No chabad.org listing of its own.",
      [who('Rabbi Shmuel Glitzenstein', 'founder', 2019)], date='2019-09'),
    e('extra-austria-vienna-seminary', 2024, 'anniversary',
      'https://collive.com/chabad-seminary-in-austria-moves-to-vienna/', 'medium',
      "COLlive, 31 May 2026, on the Chabad Seminary of Austria " + P + ": 'Now, after two beautiful and successful years "
      "based in a historic castle in Lower Austria, the seminary is excited to begin a new chapter this coming September "
      "in the heart of Vienna.' So it began about 2024. MEDIUM (counted back). No chabad.org listing of its own.",
      [who('Rabbi Zalman Raskin', 'founder', 2024), who('Blumi Raskin', 'founder', 2024)]),
    e('extra-brussels-ejcc', 2004, 'anniversary', ch(35765, 'chabad-news'), 'medium',
      "CrownHeights.info, 27 Jun 2011, 'Talking Judaism in the European Parliament' (from the Jerusalem Post) " + P +
      ": 'Rabbi Avi Tawil is the head of the European Jewish Community Center, which, he said, has been \"bringing "
      "awareness of Jewish culture to European institutions\" for the past seven years', so about 2004. The same story "
      "says these Brussels groups' young leaders 'are not Chabad emissaries per se ... they are all Lubavitcher "
      "Hassidim'. MEDIUM (counted back). No chabad.org listing of its own.", [who('Rabbi Avi Tawil', 'founder', 2004)]),
    e('extra-chabad-new-zealand', 2007, 'news', ch(11943, 'shlichus'), 'medium',
      "CrownHeights.info, 14 May 2008, 'Chabad To Open Kosher Restaurant in Christchurch' " + P + ": 'Since their "
      "arrival from Brooklyn, NY, a year ago, the Goldsteins, based in Wellington, have been steadily working toward "
      "their goal', so 2007 (CrownHeights.info, 10 Apr 2007, 5835, already thanks Rabbi Menachem Mendel Goldstein for "
      "that year's seders). MEDIUM (a report a year later; Chabad of New Zealand was then based in Wellington, and this "
      "dot is its Auckland house). No chabad.org listing of its own.",
      [who('Rabbi Menachem Mendel Goldstein', 'founder', 2007), who('Sara Goldstein', 'founder', 2007)]),
    # ---------------- bounded ----------------
    rng('6763970', ch(23320, 'chabad-news'),
        "CrownHeights.info, 2 Jan 2010, 'EJSN Completes Another Successful Lecture Tour' " + P + ": 'The EJSN, which "
        "has been operating a Jewish-content lecture network, has currently concluded yet one other successful lecture "
        "tour', with 'Rabbi Sholom Liberow, director of European Jewish Study Network (EJSN)'. So it was running in 2009. "
        + listed('2025-02-10') + " The listing came 15 years later.", [who('Rabbi Sholom Liberow', 'director')], by=2009),
    rng('7011809', ch(824687, 'chabad-news'),
        "CrownHeights.info, 15 Jun 2023, 'Rebbe Story: The Rebbe's House in the Himalayas' " + P + ": 'Rabbi Dror Shaul "
        "... relates the story of a small Chabad House in Dharamsala, India facing countless obstacles in their quest to "
        "expand and build a new home', so it existed by 2023. " + listed('2025-09-10'),
        [who('Rabbi Dror Moshe Shaul', 'director')], by=2023),
    rng('extra-spain-madrid-central', 'https://chabadmadrid.com/',
        "Its own site " + P + ": 'Chabad of Madrid has recently celebrated 40 years with Rabbi Yitzchok Goldstein the "
        "head shliach who the Rebbe sent to Spain in 1977. We have just opened a new Bet Chabad in the center of Madrid "
        "near the Gran Via' (the page is not dated; the 40 years ran to 2017), signed Rabbi Zalman Goldstein. So after "
        "2017, and open when read (Dec 2026). No chabad.org listing of its own.",
        [who('Rabbi Zalman Goldstein', 'founder')], after=2017, by=2026),
    rng('extra-albania-tirana', ch(37959, 'shlichus'),
        "CrownHeights.info, 25 Sept 2011, 'A Year of Shake-Ups Inspires Reflection, Action' " + P + ": 'Last year, when "
        "Rabbi Kaplan was appointed chief rabbi of Albania by Prime Minister Sali Berisha and Chief Rabbi of Israel Shlomo "
        "Amar, he helped organize the first minyan there in 70 years' (2010); he then lived in Thessaloniki ('a Chabad "
        "rabbi in Thessaloniki and chief rabbi of Albania'). So Chabad's work in Albania began in 2010, run from Greece; "
        "the Tirana Chabad house is later, undated (the dot is from OpenStreetMap, open in 2026). The Kinus 5787 roll "
        "call gives 2026 for Albania. No chabad.org listing of its own.",
        [who('Rabbi Yoel Kaplan', 'director', 2010)], after=2010, by=2026),
    by2004('119008',
           f"{CP}Rabbi Baruch Oberlander {E}: he was sent to Budapest in summer 5749 (1989), the start of Lubavitch of "
           "Hungary (117858, dated 1989); no year for this synagogue, so after 1989.", after=1989),
    by2004('117749',
           "CrownHeights.info, 12 Dec 2011, 'New Shluchim to Tasmania!' " + P + ": 'Rabbi Yochanan and Rochel Gordon "
           "... will IYH soon be moving on Shlichus to the island of Tasmania' (today's directors); the listing is from "
           "2004, so someone ran it before them, not dated."),
    by2004('119260', "The kindergarten and school of Chabad in Budapest (Mrs. Batsheva Oberlander); Lubavitch of "
                     "Hungary (117858) is dated 1989; no year for the school."),
    by2004('117900', "Chabad Lubavitch of Switzerland in Zurich (Rabbi Mendel Rosenfeld); nothing dated found "
                     "(CrownHeights.info searched)."),
    # ---------------- no year: notes ----------------
    fallback('1324248', "CrownHeights.info, 19 Jul 2012, 'Chabad Takes on Vital Humanitarian Role in Bulgaria' " + P +
             ": 'Rabbi Chaim Tevardovitch of Chabad of Sunny Beach, Bulgaria' (it was running in summer 2012). A 2016 "
             "profile of Rabbi Yosef Salamon (Sefer HaShluchim on Shturem.net) mentions a seasonal Chabad house in "
             "Burgas run by yeshiva students in the summers, likely this one; no start year."),
    fallback('358634', "CrownHeights.info, 22 Jun 2006, 'New Chabad House Opens in Vietnam' (Lubavitch.com) " + P +
             ": 'When Chabad representatives, Rabbi Sholem and Henny Chazan arrived in Shenzhen ... they had a list of "
             "ten Jews. Now their programs have taken off with more than 100 families'; no arrival year."),
    fallback('1027917', "The preschool of Chabad in Ho Chi Minh City; Vietnam's first Chabad house opened in summer "
             "2006 (CrownHeights.info, 22 Jun 2006, 2502, " + P + ": 'This summer, Vietnam's first Chabad house will "
             "open in Ho Chi Minh City', with the Hartmans arriving in August); no year for the preschool."),
    fallback('1618643', "The yeshiva of Chabad-Lubavitch of Central Africa in Kinshasa (Rabbi Shlomo Bentolila, there "
             "since 1991). CrownHeights.info, 3 Oct 2011, 'Jewish Services Expand in Sub-Saharan Africa' " + P +
             ": 'People find themselves unexpectedly alongside a synagogue and a yeshiva' (it was running in 2011); no "
             "start year."),
    fallback('5683401', "CrownHeights.info, 16 Nov 2022, 'As The Kinus Begins, Final Round of 24 Brand New Sefer Torah "
             "Recipients Announced' " + P + ": 'Yitzchok Elchonon and Henny Kuperman, Chabad of Northland, Whangarei, "
             "New Zealand' (the listing's city says Wellington, where the Kupermans are listed since 2025, 6776293)."),
    fallback('6776293', "The Kupermans, Chabad of Northland (Whangarei, 5683401) in 2022; Chabad of New Zealand was "
             "based in Wellington in 2008 (CrownHeights.info, 11943); no year for this house."),
    fallback('7108089', "CrownHeights.info, 21 Apr 2008, 'Israelis Abroad Celebrate Passover Under Heavy Security' " +
             P + ": 'This year we are also holding Passover seders in several new locations – Koh Phangan for "
             "example' (a seder, not yet a house); no year for this house."),
    fallback('6656076', "A newer center in Tashkent; no year found."),
    batch('214174', "The school of the Rohr Family Chabad Community Centre in Beijing: CrownHeights.info, 1 May 2006 "
          "(2102, " + P + ") mentions 'the Ganeinu school' in the new centre, so it was running by spring 2006."),
] + [auto(i) for i in [
    '3369562', '3560110', '433796', '119270', '213098', '213099', '6326183', '4578259', '5780569', '6157882',
    '6712481', '176735', '7501580', '439982', '780867', '249322', '332202', '481571', '7298128', '6607537',
    '6817736', '6893293', '7109198', '7238434', '249353', '251606', '4936722', '4936723', '4936727', '249283',
    '157624', '7239104', '118693', '6769385', '6556094', '2324367', '869991', '7463712', '7463715', '7423564',
    '7303611', '7113762', '268517', '4457348', '4923271', '5802562', '249319', '250809', '251725', '249732',
    '249734', '249317']]
  + [auto(i, MAROC) for i in ['119548', '119549', '119532', '119537', '119539', '119544', '119545', '119550', '119552',
                               '119530', '119533', '119541', '119546', '119555']]
  + [auto(i, RIGA) for i in ['119244', '119245', '119247']]
  + [auto(i, TASH) for i in ['119081', '119083', '119084', '119871', '119872', '119874', '119875']]
  + [auto(i, KISH) for i in ['119529', '119880', '119527']]
  + [auto(i, BKK) for i in ['118625', '120258']]
  + [auto(i, GENEVA) for i in ['120249', '120250']])

listings = [i for i in L if not i.startswith('extra')]
missing = sorted(set(listings) - set(B))
dup = sorted(i for i in B if i in FY)
print(len(B), 'entries; listings without one:', missing, '; ids that already had an entry:', dup)
print(Counter(v['confidence'] for v in B.values()))
json.dump(B, open('work/founding-years/batches/sm-01.json', 'w'), ensure_ascii=False, indent=1)
