# Batch r6-05 (Dec 9): start years for undated listings outside Israel, from opening and arrival reports, the
# center's own statements and counted-back anniversaries. Sources: AlloDons, Chabadpedia, Anash.org, Lubavitch.com
# (Chabad headquarters' news) and ChabadInfo. Each quote checked on its page.
# No directory lines, "there by" first mentions or listing dates.
# python3 -I work/founding-years/tools/r6/r605.py > work/founding-years/batches/r6-05.json
import copy, json
fy = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
out = {}
def put(i, year, how, confidence, src, note, heb=None):
    e = copy.deepcopy(fy[i])
    for k in ('by', 'after', 'lead', 'hebrewYear', 'date', 'season', 'hebrewDate'): e.pop(k, None)
    e.update(year=year, how=how, confidence=confidence, source=src)
    e['note'] = (note + " Before: no year (" + (fy[i].get('confidence') or '') + "). " + (fy[i].get('note') or '')).strip()
    if heb: e['hebrewYear'] = heb
    out[i] = e
def upgrade(i, confidence, src, note):
    # Same year, better source: keep the old note after "Before:".
    e = copy.deepcopy(fy[i])
    old = (fy[i].get('confidence') or '')
    e.update(confidence=confidence, source=src)
    e['note'] = (note + " Before: " + old + ". " + (fy[i].get('note') or '')).strip()
    out[i] = e

put('extra-fr-marseille-mazargues', 2018, 'anniversary', 'medium', 'https://www.allodons.fr/habad-9-sud2023',
    "AlloDons campaign 'Tous unis pour Habad 9 Sud du Rav C. Assouline' (Beth Habad Marseille 9 Sud), its 2023 annual "
    "campaign (image dated 11 Sept 2023; read Dec 9 through Firecrawl, the quote checked on the page): 'Le Beth Habad "
    "Obélisque de Mazargues illumine le quartier depuis déjà 5 ans ! Le Rav Chneor Assouline et son épouse se dévouent "
    "toute l’année au cœur du 9ème arrondissement' (5 years back from 2023: 2018). Medium (counted back). A different "
    "house from Marseille 9ème (2011). Not on chabad.org, so no listing date.")
put('6556094', 2024, 'stated', 'medium', 'https://chabadpedia.co.il/index.php/יהודה_לייב_פופאק',
    "Chabadpedia (Hebrew), article on Rabbi Yehuda Leib Popack (read Dec 9 through Firecrawl, the quote checked on the "
    "page): 'בנו, הרב רפאל פופאק - שליח הרבי לקראקוב שב פולין. בשנת תשפ\"ד עבר לעיר קטוביץ' ופתח בה בית חב\"ד עבור "
    "הסטודנטים הישראלים הלומדים רפואה בעיר' (his son Rabbi Refael Popack, the Rebbe's emissary to Kraków, Poland, in "
    "5784 moved to Katowice and opened a Chabad House there for the Israeli medical students). 5784 → 2024. Medium "
    "(one secondary source). Its chabad.org listing went up Oct 1 2024, not earlier.", heb=5784)
put('7226526', 2026, 'news', 'high', 'https://x.com/Lubavitch/status/2049650187837084136',
    "Chabad Lubavitch Headquarters (Lubavitch.com News, @Lubavitch), 30 Apr 2026, 'NEW CHABAD CENTER: CENTRAL COAST, NEW "
    "SOUTH WALES, AUSTRALIA' (read Dec 9 through Firecrawl, the quote checked on the page): 'Rabbi Nosson Kornhauser, "
    "who, along with his wife Bluma, moved there this year to establish Chabad of the Central Coast'. The same day "
    "Anash.org (https://anash.org/no-jew-left-behind-on-australias-central-coast/, checked) said Passover 2026 was "
    "'Rabbi Nosson and Bluma Kornhausers’ first as new Chabad representatives to the Central Coast'. High (a report of "
    "the time). Its chabad.org listing went up Apr 13 2026, the same year.")
put('7463715', 2022, 'news', 'low', 'https://anash.org/new-shluchim-to-bratislava-slovakia/',
    "Anash.org, 28 Nov 2022, 'New Shluchim to Bratislava, Slovakia' (read Dec 9 through Firecrawl, the quote checked on "
    "the page): 'Rabbi Sholom and Chana Sima Myers (nee Austin) are moving on Shlichus to expand Chabad activities in "
    "Bratislava, Slovakia' (also on ChabadInfo the same day). This listing is theirs (Rabbi Sholom Myers, director; "
    "Mrs. Chana Sima Myers). Low: the report is of their arrival, not of this young-professionals program itself, which "
    "may have started a little later. Its chabad.org listing went up Aug 13 2026 (a batch upload).")
put('117850', 1975, 'anniversary', 'medium', 'https://chabadinfo.com/news/strasbourg-celebrates-40-years-of-chabad/',
    "ChabadInfo, 29 Nov 2015, 'Strasbourg Celebrates 40 years of Chabad' (read Dec 9, the quote checked on the page): "
    "'In the convention center of Strasbourg, France a special dinner took place celebrating 40 years of Chabad in the "
    "city.' 40 years back from 2015: 1975. This is the city's main Chabad house (Jeunesse Loubavitch Strasbourg, 'Beth "
    "Chabad Strasbourg' on its own site), which held the dinner. Medium (counted back, one later source). Fits the "
    "house's own 'Depuis plus de 40 ans' (2025) and its site's 'active depuis plus de 50 ans'.")
put('2675205', 2011, 'stated', 'medium', 'https://chabadinfo.com/news/sarcelles-yeshiva-launches-new-era-with-shluchim/',
    "ChabadInfo, 26 May 2025, 'Sarcelles Yeshiva Launches New Era with Shluchim', the yeshiva's own announcement (read "
    "Dec 9, the quote checked on the page): 'Since 5771 (2011), the yeshiva has offered daily shiurim in both Nigleh and "
    "Chassidus' and 'Yeshiva Tiferet Bachurim welcomes Chassidishe bochurim'; led by Rabbi Menachem Mendel Biton, "
    "'shliach in Sarcelles Village for over 15 years'. Medium (a 'since' statement, not an opening report). Its chabad.org "
    "listing went up Aug 18 2014, later.", heb=5771)
upgrade('1848628', 'high', 'https://anash.org/faced-with-antisemitism-they-build/',
    "Anash.org, 9 Dec 2019, 'Faced With Antisemitism, They Build', the Assoulines' own text, signed 'Rabbi Mendel & "
    "Chaya Assouline' (read Dec 9 through Firecrawl, the quote checked on the page): 'In September 2011, Rabbi Mendel and "
    "Mrs. Chaya Assouline left Crown Heights, New York, in order to bring the light of the Rebbe’s Shlichus to the 9th "
    "district of Marseille, France'. The center's own statement: high.")
print(json.dumps(out, ensure_ascii=False, indent=1))
