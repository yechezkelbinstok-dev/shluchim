# Batch fsu-02 (Dec 9): more of the FSU outside Russia and Ukraine. New source: Chabad of Moldova's own site, chabad.md
# (its WordPress JSON, plain fetch, 2,148 posts and pages from 2008 to 2026); CrownHeights.info (WordPress JSON).
# COL now puts a bot check in front of plain requests, so it was not used.
# Run from the repo root *before* merging batches/fsu-02.json, or the "Was ... Earlier note" parts get doubled.
# python3 work/founding-years/fsu/fsu02.py > work/founding-years/batches/fsu-02.json
import json

FY = json.load(open('data/founding-years.json'))['centers']
MD = 'https://chabad.md/'
CHI = 'https://crownheights.info/'


def base(i):
    return dict(FY[i])


def was(i):
    o = FY[i]
    return f" Was {o.get('year') or 'no year'} {o.get('confidence')}. Earlier note: " + o.get('note', '')


def e(i, year, conf, source, note, people=None, how='stated', **kw):
    d = base(i)
    d.update({'year': year, 'confidence': conf, 'source': source, 'how': how, 'note': note + was(i)})
    for k in ('by', 'after', 'date', 'hebrewYear', 'hebrewDate'):
        d.pop(k, None)
    d.update(kw)
    if people:
        d['people'] = people
    return i, d


def add(i, text):
    d = base(i)
    d['note'] = d['note'] + ' Checked Dec 9 (fsu-02): ' + text
    return i, d


B = dict([
    e('extra-moldova-bendery', 2022, 'low', MD + 'photo-from-bender/',
      "Chabad of Moldova's own news, 25 Oct 2022, 'PHOTO FROM BENDER': 'Chabad Rabbi Mendy Gotzel, along with his wife Leah, "
      "led the prayers and celebrations'; its Russian post the same day on Sukkos in Bender calls him 'Посланник Хабада – "
      "раввин Приднестровья' (Chabad's emissary, the rabbi of Transnistria), and on 2 Dec 2022 it invites the Jews of Bender "
      "'каждую пятницу и субботу к встрече Шаббата с раввином Приднестровья Менделем Гоцель' (every Friday and Shabbos, to "
      "Shabbos with the rabbi of Transnistria, Mendel Gotzel). Before that the Gotzels were Kishinev shluchim who came to "
      "Bender for the holidays (the Seder from Pesach 2019; a Chanukah trip in Dec 2021; online classes in Jan 2022; the "
      "May 2022 Seder 'for the communities of Bender and Beltsy'). On 17 Jan 2024 the Kishinev kindergarten said goodbye "
      "to the family 'в честь переезда ... в Бендеры' (on their move to Bender). LOW: Oct 2022 is the first mention of him "
      "as the rabbi there, not a stated start (the site's posts from Jan to Oct 2022 still have him visiting).",
      people=[{'name': 'Rabbi Mendel (Mendy) Gotzel', 'role': 'director', 'from': '2022'},
              {'name': 'Leah Gotzel', 'role': 'co-director', 'from': '2022'}], how='first-mention'),
    e('119529', 1989, 'low', MD + 'glazier-shul-in-chisinau/',
      "Chabad of Moldova's page on the Glazier Shul (the 'Синагога стекольщиков' on Chabad-Lubavitch Street 8, 'known today "
      "as the central synagogue of Chabad in Chisinau', the one synagogue that stayed open under Soviet rule): 'After the "
      "fall of the Soviet Union, emissaries of Chabad, Rabbi Zalman Abelsky of blessed memory and his wife Leah, arrived in "
      "Chisinau and began rebuilding Jewish communal life. Since then, Glazier Shul has become the active Jewish center of "
      "the city'. Abelsky in an interview on the same site (2018): 'Когда мы приехали в конце 1989 года' (when we came, at "
      "the end of 1989). So the synagogue became Chabad's when the Abelskys came, the year of Chabad Lubavitch of Moldova "
      "(117940, 1989). LOW: that this listing is the Glazier Shul is our reading (it is Chabad's synagogue in Kishinev).",
      people=[{'name': 'Rabbi Zalman Abelsky', 'role': 'founder', 'from': '1989', 'note': 'until his passing, 29 Sivan 5774 (2014)'}]),
    add('117940', "Chabad of Moldova's own site agrees on 1989: Abelsky in a 2018 interview, 'Когда мы приехали в конце 1989 "
        "года' (we came at the end of 1989), and its Chief Rabbinate page, 'In 1989, Rabbi Zalman Abelsky zt\"l and Rebbetzin "
        "Leah Abelsky ... were sent to Moldova by the Lubavitcher Rebbe'; its About page and his biography there say 1990. "
        "His earlier shlichus (the Rebbe Rayatz sent him to Romania in 1948) is in data/history-records.json."),
    add('118693', "Chabad of Moldova's site (2018): the community paper 'Истоки' was 'созданной рэб Залманом' (created by Reb "
        "Zalman Abelsky), now 'Истоки Жизни', published by Chabad Lubavitch Moldova. No year for its first issue found."),
    add('6769385', "Chabad of Moldova's site: CYP Moldova held a night in the sukkah in Oct 2026; no start found."),
    add('extra-moldova-airport', "Chabad of Moldova's page 'Airport Chabad Center' (2026): a Chabad house at Kishinev "
        "International Airport, run by Rabbi Shmuel Zalmanov, 'not currently active'; no opening date given. Rabbi Zushe "
        "Abelsky (COLlive's Illuminations, Nov 2025): 'Meeting the needs as they appeared, we opened a Chabad house in the "
        "airport', also no year."),
    add('extra-moldova-beltsy', "Chabad of Moldova's news has the Kishinev shluchim visiting Beltsy for Chanukah (Dec 2018) "
        "and a Seder 'for the communities of Bender and Beltsy' (May 2022); no resident rabbi named."),
    add('332202', "CrownHeights.info, 29 Aug 2019 (a new building for Or Avner in Tbilisi): 'Rabbi Meir and Tzippy "
        "Kozlovsky, who direct Chabad's far-reaching operation for Georgia's 4,000 Jews, moved to the capital in 2005'. "
        "The school's own start is not stated, and it may be older than them (its listing went up Dec 2005)."),
    add('481571', "CrownHeights.info, 29 Aug 2019: the new Or Avner campus has 'side by side kindergarten and elementary "
        "buildings'; the Kozlovskys came to Tbilisi in 2005. The kindergarten's own start is not stated."),
    add('249322', "CrownHeights.info, 11 Oct 2013: 'In 2000, Rabbi Shmuel Kot and his wife settled here'; a new 'Beit "
        "Midrash and Children's Center' opened in Tallinn in late September 2013. That is after this listing went up (6 Jan "
        "2005), so a new building, not its start; between 2000 and 2005, no year."),
    add('119247', "Lechaim, June 2002 (issue 122), on ten years of the Glazmans in Riga (since 1992): 'открыты национальные "
        "детский сад и школа, работают зимний и летний детские лагеря' (a kindergarten and school opened, winter and summer "
        "camps run). So the camps ran by 2002; not a year."),
])
print(json.dumps(B, indent=1, ensure_ascii=False))
