# Batch r6-06 (Dec 10): Merkos's new-shluchim grants (Keren Hashluchim's New Shluchim Initiative), matched to undated
# listings outside Israel. The grant lists name couples starting a new shlichus; read through Firecrawl, each line
# checked on its page. No directory lines, "there by" first mentions or listing dates.
# python3 -I work/founding-years/tools/r6/r606.py > work/founding-years/batches/r6-06.json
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

assert fy['7463715']['year'] == 2022
upgrade('7463715', 'medium', 'https://anash.org/new-shluchim-to-bratislava-slovakia/',
    "Medium now: Merkos's own New Shluchim Initiative page (https://nsi.kerenhashluchim.org/, 'Grant Impact Report', "
    "read Dec 10 through Firecrawl, checked on the page) lists 'Rabbi Sholom & Chana Sima Myers / Chabad Slovakia Youth "
    "and Young Professionals / Bratislava, Slovakia / 100% disbursed' among the new shluchim given a grant 'to help young "
    "couples put down roots and build a Chabad Center of their own'; and Anash.org, 19 Nov 2022, 'Sixty New Shluchim "
    "Grants Announced in Honor of Kinus' (https://anash.org/sixty-new-shluchim-grants-announced-in-honor-of-kinus/, "
    "checked) names 'Rabbi and Mrs. Sholom and Chana Sima Myers, Bratislava, Slovakia' ('Each new shliach is receiving a "
    "two-year grant from Merkos to jumpstart their shlichus'). So this young-professionals program is the Myers' new "
    "shlichus of 2022, the doubt that kept it low.")
put('5688581', 2022, 'news', 'low', 'https://anash.org/sixty-new-shluchim-grants-announced-in-honor-of-kinus/',
    "Anash.org, 19 Nov 2022, 'Sixty New Shluchim Grants Announced in Honor of Kinus' (read Dec 10 through Firecrawl, "
    "checked on the page): Merkos's 120 new-shluchim grants of 5782 ('Each new shliach is receiving a two-year grant from "
    "Merkos to jumpstart their shlichus') include 'Rabbi and Mrs. Sholom Ber and Shaina Miriam Gershovitz, S Petersburg, "
    "Russia'. Merkos's New Shluchim Initiative page (https://nsi.kerenhashluchim.org/, checked) names their grant 'Chabad "
    "of Nevsky District, S. Petersburg, Russia' (100% disbursed); this listing is theirs (Rabbi Shalom Dov Ber and Mrs. "
    "Shaina Miriam Gershovitz). Low: a grant to new shluchim, not an opening report; they may have begun in 2021. Its "
    "chabad.org listing went up Nov 2 2022, the same year.")
print(json.dumps(out, ensure_ascii=False, indent=1))
