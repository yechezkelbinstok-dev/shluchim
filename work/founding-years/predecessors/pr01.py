# Batch pr-01 (Dec 8): earlier people. The 19 dated centers whose chabad.org listing went up two or more years
# before the year we had were checked against the Internet Archive's old copies of their chabad.org pages (read through
# Firecrawl; web.archive.org itself is blocked here), which name the people running each center at the time.
# Run from the repo root *before* merging batches/pr-01.json, or the "Was ... Earlier note" parts get doubled.
import json

FY = json.load(open('data/founding-years.json'))['centers']
LD = json.load(open('data/chabad-listing-dates.json'))['dates']
FC = "(read Dec 8 through Firecrawl)"


def arc(ts, path):
    return f"https://web.archive.org/web/{ts}/http://www.chabad.org/centers/default_cdo/aid/{path}"


def ia(ts, path, date):
    return f"The Internet Archive's copy of its chabad.org page, {date} ({arc(ts, path)}) {FC}: "


def e(i, year, conf, source, note, people=None, how='stated', **kw):
    old = FY[i]
    d = dict(old)
    note = note + f" Was {old.get('year') or 'no year'} {old['confidence']}. Earlier note: " + old['note']
    d.update({'year': year, 'confidence': conf, 'source': source, 'how': how, 'note': note})
    d.update(kw)
    if people:
        d['people'] = people
    return i, d


def add(i, text):
    d = dict(FY[i])
    d['note'] = d['note'] + ' Checked Dec 8 (pr-01, earlier people): ' + text
    return i, d


BEV = ('20071224144827', '402434/jewish/Chabad-of-Beverly.htm')
RICE = ('20120819001124', '157731/jewish/Chabad-On-Campus.htm')
DAVIE = ('20111115004422', '1479894/jewish/Chabad-of-West-Davie.htm')
YARD = ('20111020182204', '1618146/jewish/Chabad-of-Yardley.htm')

B = dict([
    e('402434', None, 'fallback', arc(*BEV),
      ia(*BEV, '24 Dec 2007') + "'Chabad of Beverly', 9 Whitaker Way, Beverly, MA; 'Rabbi Shmuel Greene, "
      "Co-director', 'Mrs. Esther Greene, Co-director' (its phone, 732-485-7122, is a New Jersey number). So the "
      "listing, up since 12 July 2006, was first the Greenes' Chabad of Beverly, 17 years before the Barbers came "
      "in August 2023 to establish Chabad of Beverly-Salem. When the Greenes began, and how long they stayed, was not "
      "found. A place's year is its first Chabad rabbi's, so the year is now the listing's (2006), a fallback.",
      [{'name': 'Rabbi Shmuel Greene', 'role': 'director', 'seen': '2007'},
       {'name': 'Esther Greene', 'role': 'director', 'seen': '2007'},
       {'name': 'Rabbi Mendel Barber', 'role': 'director', 'from': '2023'},
       {'name': 'Fraidy Barber', 'role': 'director', 'from': '2023'}],
      how='listing', listed=LD['402434']),
    e('157731', None, 'by2004', arc(*RICE),
      ia(*RICE, '19 Aug 2012') + "'Chabad On Campus', Houston, TX; 'Rabbi Yitzchok Schmukler, Co-Director', "
      "'Mrs. Malky Schmukler, Co-Director' (the same in April 2013). The Schmuklers were associate directors of "
      "Chabad at the Texas Medical Center (Aishel House) by 2006 (CrownHeights.info, 2 Feb 2006: 'under the "
      "directorship of Rabbi Lazer & Rochel Lazaroff and Rabbi Yitzchok & Malky Schmukler'), and moved to League "
      "City in the summer of 2012 to start Chabad of the Bay Area. The listing went up 2 Aug 2004. So Chabad on "
      "Campus in Houston was there long before the Slonims (2016), at least from 2004; who began it and when was not "
      "found. No year (by 2004).",
      [{'name': 'Rabbi Yitzchok Schmukler', 'role': 'director', 'seen': '2012'},
       {'name': 'Malky Schmukler', 'role': 'director', 'seen': '2012'},
       {'name': 'Rabbi Shmuli (Shmuel) Slonim', 'role': 'director', 'from': '2016'},
       {'name': 'Nechama Slonim', 'role': 'director', 'from': '2016'}],
      how='range', by=2004),
    e('1479894', 2011, 'low', arc(*DAVIE),
      ia(*DAVIE, '15 Nov 2011') + "'Chabad of West Davie', 256 East Royal Cove Circle, Davie; 'Rabbi Adi Goodman, "
      "Co-director', 'Mrs. Malky Goodman, Co-director'. CrownHeights.info, 24 Nov 2011 ('Holocaust Survivors' "
      "Cooking Inspires Florida Women'): 'Malky Goodman of Chabad West Davie'. The listing went up 28 March 2011, and "
      "The Rebbe's Impact also has Chabad of West Davie in 2011. The Goodmans went on to found Chabad at Monterra "
      "(2013, its own entry), and the Spalters founded Chabad of West Davie anew in 2014 on this listing. A place's "
      "year is its first Chabad rabbi's: 2011, low (it rests on the listing date; the Goodmans may have begun a "
      "little earlier).",
      [{'name': 'Rabbi Adi Goodman', 'role': 'founder', 'seen': '2011'},
       {'name': 'Malky Goodman', 'role': 'founder', 'seen': '2011'},
       {'name': 'Rabbi Mendel Spalter', 'role': 'director', 'from': '2014'},
       {'name': 'Mushky Spalter', 'role': 'director', 'from': '2014'}],
      how='first-mention'),
    e('1618146', 2011, 'low', arc(*YARD),
      ia(*YARD, '20 Oct 2011') + "'Chabad of Yardley', 1444 Yardley Newtown Road, under Rabbi Yehuda Shemtov "
      "(Lubavitch of Bucks County), with 'Rabbi Beryl Frankel, Program Coordinator'. The Rebbe's Impact has Chabad "
      "Lubavitch of Yardley as a center in 2011. So Chabad of Yardley ran as a branch of Lubavitch of Bucks County by "
      "October 2011, four years before the Blechers (2015). 2011, low: the listing went up in September 2011 on the "
      "same day as The Shul at Yardley's, so it may be a little older.",
      [{'name': 'Rabbi Yehuda Shemtov', 'role': 'director', 'seen': '2011'},
       {'name': 'Rabbi Beryl Frankel', 'role': 'staff', 'seen': '2011', 'note': "'Program Coordinator'"},
       {'name': 'Rabbi Zalman Blecher', 'role': 'director', 'from': '2015'},
       {'name': 'Chaya Blecher', 'role': 'director', 'from': '2015'}],
      how='first-mention'),
    e('1618143', None, 'range', 'https://www.chabad.org/jewish-centers/1618143',
      "Its chabad.org listing went up in September 2011, on the same day as Chabad of Yardley's, which the Internet "
      "Archive shows running in October 2011 under Rabbi Yehuda Shemtov with Rabbi Beryl Frankel (see 1618146). So "
      "it is older than the Blechers' arrival in 2015, at least as a listing; no start year was found. Range: by "
      "2011.", how='range', by=2011),
    add('2706607', "The Goodmans ran Chabad of West Davie before Monterra: the Internet Archive's copy of that "
        "chabad.org page (15 Nov 2011) has 'Rabbi Adi Goodman, Co-director' and 'Mrs. Malky Goodman, Co-director', "
        "and its listing went up 28 March 2011 (see 1479894, now 2011)."),
    add('164086', ia('20071224152225', '164086/jewish/Chabad-of-Quincy.htm', '24 Dec 2007') + "'Chabad of Quincy', "
        "1356 Quincy Shore Drive, Quincy; 'Rabbi Shmuel Bronstein, Director', 'Mrs. Elisheva Bronstein, "
        "Co-director' (site HQchabad.com). The same listing was 'Hingham-Quincy Chabad' in the archive's copies from "
        "2010 to 2018 and 'Chabad of the South Shore' by Dec 2020. So before the Lezells it was the Bronsteins' "
        "center in Quincy and Hingham, a different town from Plymouth; the year stays 2015 for the Plymouth center."),
    add('594376', ia('20071224031408', '594376/jewish/Chabad-Kauai.htm', '24 Dec 2007') + "'Chabad Kauai', Kapa'a; "
        "'Rabbi Michoel Goldman, Director' (site JewishKauai.org). The same couple: no one before the Goldmans, who "
        "directed it from New York before moving there in 2013."),
    add('117685', ia('20080510205120', '117685/jewish/Chabad-of-Mineola.htm', '10 May 2008') + "'Rabbi Anchelle "
        "Perl, Co-director', 'Mrs. Bluma Perl, Co-director', 'Rabbi Shmuel N. Spielman, Asst. Director'. The same "
        "people as today; the copy does not reach back to 1990."),
    add('118566', ia('20080511040438', '118566/jewish/Chabad-Center-for-Jewish-Life.htm', '11 May 2008') +
        "'Rabbi Shimon Kramer, Director', 'Mrs. Chana Kramer, Program Director'. The same couple; no one before them "
        "(the listing went up 22 July 2004, chabad.org's first online day)."),
    add('312343', ia('20080619163735', '312343/jewish/Chabad-Dutchess.htm', '19 June 2008') + "'Chabad Dutchess', "
        "150 College Avenue, Poughkeepsie; 'Rabbi Hanoch Hecht, Co-director', 'Mrs. Tzivie Hecht, Co-director'. "
        "CrownHeights.info, 16 Sept 2007 (from the Poughkeepsie Journal): 'the new Chabad Jewish Center of Dutchess "
        "County in Rhinebeck', Rabbi Hanoch Hecht 'co-founder'. The Hechts are the first names on record; who, if "
        "anyone, ran the listing in its first two years (from Sept 2005) was not found. The Rebbe's Impact's 2005 is "
        "probably the listing date."),
    add('397245', ia('20081224105600', '397245/jewish/Camp-Gan-Israel-South-Padre-Island.htm', '24 Dec 2008') +
        "the listing was then 'Camp Gan Israel South Padre Island', an overnight camp at 904 Padre Boulevard under "
        "Rabbi Shimon Lazaroff's regional headquarters in Houston; by Sept 2010 it was Chabad of the Rio Grande Valley. "
        "So the earlier use of the listing was the summer camp, not a Chabad house: the Hechts' 2010 stays."),
])
print(len(B), sum(1 for v in B.values() if v.get('year')))
json.dump(B, open('work/founding-years/batches/pr-01.json', 'w'), ensure_ascii=False, indent=1)
