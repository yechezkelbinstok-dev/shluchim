# Batch ru-02 (Dec 8): the Russian years that rest on the Rebbe's Impact (therebbesimpact.com) checked against FEOR's
# city pages (saved in feor-lines.txt). Writes batches/ru-02.json; run before merging it.
import json

FY = json.load(open('data/founding-years.json'))['centers']
F = "(read Dec 8, the quote checked on the page)"


def feor(slug):
    return f'https://feor.ru/administrative-units/{slug}/'


FEOR = "FEOR (the Federation of Jewish Communities of Russia, Chabad's umbrella body there), its page for "


def up(i, conf, source, note, people=None, **kw):
    old = FY[i]
    d = dict(old)
    d.update({'confidence': conf, 'source': source, 'how': 'stated',
              'note': note + f" Was {old.get('year')} {old['confidence']} (the Rebbe's Impact). Earlier note: " + old['note']})
    d.update(kw)
    if people:
        d['people'] = people
    return i, d


def add(i, text):
    d = dict(FY[i])
    d['note'] = d['note'] + ' FEOR check (Dec 8): ' + text
    return i, d


B = dict([
    up('118481', 'high', feor('ufa'),
       f"{FEOR}Ufa, Rabbi Dan Krichevsky's bio {F}: 'С 1999 по настоящее время назначен и работает Главным раввином "
       "республики Башкортостан' (from 1999 to now, chief rabbi of Bashkortostan). The Rebbe's Impact also gives 1999.",
       [{'name': 'Rabbi Dan Krichevsky', 'role': 'founder', 'from': '1999'}]),
    up('118246', 'high', feor('samara'),
       f"{FEOR}Samara, Rabbi Shlomo Deutch's bio {F}: 'с которой в 1997 году переехал в Самару. Раввин Шломо возглавил "
       "самарское религиозное общество по приглашению главного раввина России' (with his wife he moved to Samara in "
       "1997 and headed the Samara religious community at the chief rabbi's invitation). Chabadpedia (5757) and the "
       "Rebbe's Impact also give 1997.",
       [{'name': 'Rabbi Shlomo Deutch', 'role': 'founder', 'from': '1997'}]),
    add('249394', f"{FEOR}Dzerzhinsk {F}: 'В 2005 году в некогда закрытом городе ... Дзержинске, была открыта "
        "синагога.' (a synagogue opened in 2005). That agrees, but the listing was already up in Jan 2005, so the "
        "community may be older than its synagogue; left MEDIUM."),
    add('6764328', f"{FEOR}Dzerzhinsk {F}: a synagogue opened there in 2005; the same community as 249394. Left MEDIUM."),
    add('249372', f"{FEOR}Astrakhan {F}: Rabbi Israel Melamed 'С 2010 г. является раввином еврейской общины г. Астрахань' "
        "(its rabbi from 2010), and the community belongs to FEOR; no earlier Chabad rabbi named or dated. Left MEDIUM."),
    add('237930', f"{FEOR}Birobidzhan {F}: 'Еврейская религиозная община «Фрейд» организована в июле 1997 года.' (the "
        "religious community 'Freid' was set up in July 1997); no Chabad rabbi dated. 2002 is probably the first Chabad "
        "rabbi; left MEDIUM."),
    add('237954', f"{FEOR}Vladivostok {F}: the community center was set up in 1992 and 'В 1999 году Владивостокская община "
        "присоединилась к ФЕОР' (joined FEOR in 1999); no Chabad rabbi dated. Left MEDIUM."),
    add('225488', f"{FEOR}Veliky Novgorod {F}: Jewish life restarted in 1990 (a cultural society); the Orthodox religious "
        "community was registered in 2002. No rabbi dated. Left MEDIUM."),
    add('4497624', f"{FEOR}Novokuznetsk {F}: Rabbi Menachem Rabinovitz 'В 2019 г. переехал в г.Новокузнецк' (moved to "
        "Novokuznetsk in 2019; before that rabbi of Dzerzhinsk's synagogue from Sept 2011), so 2019 is his arrival. "
        "The community dates from 1993, 'В 1999 году еврейская община вошла в состав ФЕОР' (joined FEOR in 1999), and "
        "its community center opened in 2001. He may be its first Chabad rabbi, but FEOR does not say so. Left MEDIUM."),
    add('119870', f"{FEOR}St. Petersburg {F}: the community chairman's bio, 'В 1991 году создал и возглавил первую в "
        "Санкт-Петербурге еврейскую среднюю общеобразовательную школу № 224, при Большой Хоральной синагоге' (in 1991 he "
        "set up and headed School No. 224 at the Grand Choral Synagogue). That agrees with 1991, but Rabbi Pewzner, "
        "Chabad's emissary, came only in July 1992, so the school began before it was Chabad's. Left MEDIUM."),
    add('117886', "FEOR's Rostov page has the community's revival in the 1990s (a Sunday school, then the Or Menachem "
        "school and a mikveh) and Rabbi Chaim Friedman coming in 2003, no earlier year. Chabadpedia's article on Rabbi "
        "Elyashiv Kaplun has him as the Rebbe's emissary in Rostov once the Iron Curtain opened, with no year. Left "
        "MEDIUM."),
])

print(len(B))
json.dump(B, open('work/founding-years/batches/ru-02.json', 'w'), ensure_ascii=False, indent=1)
