# Batch cb-01 (Dec 8): chabad.org's May 2014 Caribbean round-up applied to the Caribbean listings it names (owner, Dec 8:
# "The 2014 one is good. Why don't you use it?"). Every one already had a year; this adds the story as a source and
# raises a year to HIGH where the story is backed by a chabad.org listing that went up the same year (as Sunshine
# Coast, sm-01) or was written within months of the start.
#   python3 -I work/founding-years/small-world/cb01.py  -> work/founding-years/batches/cb-01.json
import json, copy

FY = json.load(open('data/founding-years.json'))['centers']
URL = 'https://www.chabad.org/news/article_cdo/aid/2598706'
S = ("Chabad.org News, 28 May 2014, 'Caribbean Islands Offer Sand, Sea—and Full Access to Jewish Services' (" + URL +
     "; read Dec 8 through Firecrawl, the quote checked on the page)")


def up(i, quote, verdict, conf=None, year=None, source=True, **kw):
    v = copy.deepcopy(FY[i])
    old_conf, old_year, old_src = v.get('confidence'), v.get('year'), v.get('source')
    if year is not None:
        v['year'] = year
    if conf:
        v['confidence'] = conf
    if source:
        v['source'] = URL
        v['how'] = 'news'
    was = f"Was {old_year} {old_conf}" + (f" (source {old_src})" if source and old_src != URL else '') + '.'
    v['note'] = f"{S}: {quote} {verdict} {was} Earlier note: {v.get('note', '')}"
    v.update(kw)
    return i, v


B = dict([
    up('118318', "'In 1999, Rabbi Mendel and Rochie Zarchi would be the first Chabad couple to move full-time to serve "
       "local Jewish residents'.", "MEDIUM (two later sources that agree, this story and the Kinus 5787 roll call; its "
       "chabad.org listing is from the first 2004 directory, so no listing of the time)."),
    up('287605', "'Joining the Zarchis, Rabbi Asher and Henya Federman moved to the U.S. Virgin Islands in 2005.'",
       "HIGH (this story, the Kinus 5787 roll call, and the chabad.org listing that went up on June 2 2005 all give "
       "2005).", conf='high'),
    up('671098', "'They were followed by Shimon and Michal Pelman, who moved to the Dominican Republic in 2008.'",
       "HIGH (this story, Merkos's records and the chabad.org listing that went up on May 5 2008 all give 2008).",
       conf='high'),
    up('942512', "'The following year [2009], Rabbi Moshe and Simcha Nemni founded Chabad-Lubavitch of Martinique, and "
       "Rabbi Moishe and Sara Chanowitz settled in St. Maarten.'", "HIGH (this story, Merkos's records and the "
       "chabad.org listing that went up on Aug 30 2009 all give 2009).", conf='high'),
    up('2399960', "'Rabbi Ahron and Chaya Blasberg made Aruba their home in the very end of December, catching the last "
       "few weeks of the major tourist season' (December 2013).", "HIGH (a report five months on, with the month; "
       "Merkos's records give 2013 and the chabad.org listing went up on Jan 17 2014).", conf='high', date='2013-12'),
    up('2466586', "'In 2013 ... Rabbi Boruch and Chaya Rozmarin set up a Chabad on Campus for Jewish medical students in "
       "Grenada'.", "HIGH (a report within months; Merkos's records also give 2013, and the chabad.org listing went "
       "up on Feb 13 2014).", conf='high'),
    up('503725', "'On the Mexican coast, Rabbi Mendel and Rachel Druk opened the doors of Chabad Jewish Center of "
       "Cancun in 2006'.", "This later round-up says 2006, against the report of the time (July 2007, the Druks' move "
       "'last Monday'), so 2007 stays HIGH; noted only.", source=False),
    up('1294865', "'Rabbi Mendel and Chaya Goldberg opened a branch in Playa del Carmen in 2010.'",
       "Agrees with the report of the time; stays HIGH. Noted only.", source=False),
])
for k, v in B.items():
    print(k, v['name'], '|', FY[k].get('year'), FY[k].get('confidence'), '->', v['year'], v['confidence'])
json.dump(B, open('work/founding-years/batches/cb-01.json', 'w'), ensure_ascii=False, indent=1)
