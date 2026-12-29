"""Place names as chassidim spell them, for the history's places, the Rebbeim's seats and the Tanya printings
(scripts/build-growth.py, scripts/build-tanya.py). Owner, Dec 29: "use chassidish spellings like otvotsk".

The Ukrainian towns as the main map has them (scripts/build-data.mjs UA_NAMES: owner, Oct 26, "always keep Russian
names, never Ukrainian recent changes"), and the Polish, Lithuanian, Latvian and Belarusian towns by their names in
the chassidim's mouths, not today's official spelling. A name in brackets after the official one is the one kept
("Kaunas (Kovno)": Kovno).

    from chassidish_names import chassidish
    chassidish('ul. Słowackiego 1–3, Otwock (prewar numbering)')  # 'ul. Słowackiego 1–3, Otvotsk (prewar numbering)'
"""
import re

# (official spelling, with its bracketed name where the record has one -> the chassidish one)
NAMES = {
    # Poland
    'Otwock': 'Otvotsk', 'Łódź': 'Lodz', 'Kraków': 'Krakow', 'Warszawa': 'Warsaw', 'Poznań': 'Poznan',
    'Chełm': 'Chelm', 'Kałuszyn': 'Kalushin', 'Łęczna': 'Lenchna', 'Raciąż': 'Racionz', 'Stopnica': 'Stopnitz',
    # Lithuania, Latvia
    'Vilnius (Vilna)': 'Vilna', 'Vilnius': 'Vilna', 'Kaunas (Kovno)': 'Kovno', 'Kaunas': 'Kovno',
    'Panevėžys (Ponevitch)': 'Ponevezh', 'Rokiškis': 'Rakishok', 'Švenčionys': 'Sventzian', 'Druskininkai': 'Druskenik',
    'Daugavpils': 'Dvinsk', 'Dagavfils (Dvinsk)': 'Dvinsk',
    # Belarus
    'Lyubavichi': 'Lubavitch', 'Lyady': 'Liadi', 'Shklow': 'Shklov', 'Kopys': 'Kopust', 'Babinavichy': 'Babinovitch',
    'Babruysk': 'Bobruisk', 'Bykhaw': 'Bychov', 'Barysaw': 'Borisov', 'Mstsislaw': 'Mstislav', 'Dokshytsy': 'Dokshitz',
    'Baranavichy': 'Baranovitch', 'Hlybokaye': 'Glubok', 'Kublichy': 'Kublitch', 'Haradok': 'Horodok',
    'Beshenkovichi': 'Beshenkovitch', 'Dubrowna': 'Dubrovna', 'Shchadryn': 'Shchedrin', 'Rahachow': 'Rogatchov',
    'Polatzk': 'Polotsk',
    # Ukraine (as UA_NAMES), and the chassidish towns
    'Kyiv': 'Kiev', 'Kharkiv': 'Kharkov', 'Dnipro': 'Dnepr', 'Lviv (Lemberg)': 'Lvov', 'Lviv': 'Lvov',
    'Zhytomyr': 'Zhitomir', 'Chernihiv': 'Chernigov', 'Chernivtsi': 'Chernovtsy', 'Mykolaiv': 'Nikolayev',
    'Kremenchuk': 'Kremenchug', 'Berdychiv': 'Berdichev', 'Cherkasy': 'Cherkassy', 'Odesa': 'Odessa',
    'Sloviansk': 'Slavyansk', 'Kryvyi Rih': 'Krivoy Rog', 'Bila Tserkva': 'Belaya Tserkov', 'Rivne': 'Rovno',
    'Shepetivka': 'Shepetovka', 'Shefetovka': 'Shepetovka', 'Krolevets': 'Krolevetz', 'Oleksandriia': 'Aleksandria',
    'Hadiach': 'Haditch', 'Hadich': 'Haditch', 'Nizhyn': 'Nezhin', 'Medzhybizh': 'Mezhibuzh', 'Malakhovka': 'Malachovka',
    'Hannopil (Anipoli)': 'Anipoli', 'Hannopil': 'Anipoli', 'Chornobyl': 'Chernobyl',
    'Mezhyrichchia (Mezritch)': 'Mezritch', 'Mezhyrichi (Mezritch)': 'Mezritch', 'Meseritch': 'Mezritch',
    'Novohrad-Volynskyi (Zviahel)': 'Zvhil', 'Novograd-Valinski': 'Zvhil', 'Kamianets-Podilskyi': 'Kamenetz-Podolsk',
    'Mohyliv-Podilskyi': 'Mogilev-Podolsk', 'Mohyliv-Podil’s’kyi': 'Mogilev-Podolsk', 'Khmilnyk': 'Chmelnik',
    # Moldova, Georgia
    'Chișinău': 'Kishinev', 'Tbilisi': 'Tiflis',
}
_RE = re.compile('|'.join(r'(?<!\w)' + re.escape(k) + r'(?!\w)' for k in sorted(NAMES, key=len, reverse=True)))


def chassidish(s):
    """The name with each town in it as chassidim spell it."""
    return _RE.sub(lambda m: NAMES[m.group(0)], s) if isinstance(s, str) and s else s
