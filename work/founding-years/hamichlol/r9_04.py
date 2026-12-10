# Batch r9-04 (Dec 10): FSU listings dated from Russian-language sources, mostly Lechaim (lechaim.ru, the monthly of
# the Federation of Jewish Communities of the CIS; its archive pages 1999-2004 read with plain fetch). Owner: "keep going,
# close the gap / But prioritizing outside of Israel".
#   python3 -I work/founding-years/hamichlol/r9_04.py  -> work/founding-years/batches/r9-04.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, keep, who, listed, dump

R = "(read Dec 10, plain fetch, the quote checked on the page)"
L139 = "https://lechaim.ru/ARHIV/139/fede01.htm"
B = dict([
    e('249510', 2003, 'stated', 'http://oravner-ufa.ru/', 'medium',
      "The Or Avner school of Ufa, its own site " + R + ": 'Школа открыта в 2003 году' (the school opened in 2003). "
      "Lechaim, Nov 2003 (issue 139, " + L139 + ") " + R + ": 'Открыла двери первая в Уфе еврейская средняя школа «Ор "
      "Авнер»' (Ufa's first Jewish secondary school, Or Avner, opened its doors) and, in its round-up of the school year, "
      "'В средней школе столицы Башкирии Уфы открыли еврейские учебники четыре десятка учеников' (forty pupils at the "
      "secondary school of Ufa). This listing is the 'Jewish High School' at Gertzena str. 14, the address of the Or Avner "
      "secondary school (АНО СОШ «Ор Авнер», Ufa, ul. Gertsena 14, in the company register and on Yandex Maps, which "
      "says it no longer works there). " + listed('249510') + " MEDIUM (its own site and the network's magazine).",
      hebrewYear=5764),
    e('250838', 1994, 'stated', 'https://djc.com.ua/ru/novosti/horu-malychykov-pyrhej-ukrayna-yspo/', 'medium',
      "The Dnipro Jewish Community's site, 14 Aug 2007, 'Хору мальчиков «Пирхей Украина» исполнилось 13 лет!' " + R +
      ": 'Сегодня исполняется 13 лет со дня первого выступления хора мальчиков «Пирхей Украина». Тогда, 14 августа 1994 "
      "года, состоялось первое выступление хора в клубе радиозавода «Весна»' (13 years since the boys' choir's first "
      "concert, on 14 Aug 1994 at the Vesna radio plant's club); its producer is Sholom Nakhshon. " + listed('250838') +
      " MEDIUM (its own community's page; the first concert taken as the start).", date='1994-08-14'),
    e('118883', 1998, 'stated', 'https://www.lechaim.ru/ARHIV/165/VZR/d1.htm', 'medium',
      "Lechaim, Jan 2006 (issue 165), 'Днепропетровск обетованный' " + R + ": 'В здании «малой» синагоги на улице "
      "Коцюбинского уже семь лет, с лета 1998 года, работает ешива «Нахлас Леви» – гдола' (in the small synagogue on "
      "Kotsyubinsky St., the Nachlas Levi yeshiva gedola has run for seven years, since summer 1998), its head Elisha "
      "Baran. " + listed('118883') + " MEDIUM (the network's magazine).", [who('Rabbi Elisha Baran', 'head', 2005)]),
    e('249347', 1994, 'stated', 'https://tsn.ua/ru/ukrayina/evreyskie-blagotvoritelnye-fondy-kakie-obschestvennye-organizacii-pomogayut-ukraincam-1943011.html', 'medium',
      "TSN (Ukrainian news site), 29 Dec 2021, on Jewish charities " + R + ": 'Хесед Менахем. Она была основана в 1994 "
      "году при поддержке \"Американского Еврейского Объединённого Распределительного Комитета\" и названа в честь "
      "Любавического Ребе' (Hesed Menachem was founded in 1994 with the Joint's support and named for the Lubavitcher "
      "Rebbe). It was running by 1997: Lechaim, Oct 2002 (issue 126, https://lechaim.ru/ARHIV/126/fede.htm) marks five "
      "years of its day center. " + listed('249347') + " MEDIUM (a news site's profile).") ,
    e('249421', 2003, 'news', L139, 'low',
      "Lechaim, Nov 2003 (issue 139) " + R + ": 'для работы со школами из Израиля в этом году приехали девять раввинов. "
      "Направились они в разные концы бывшего СССР, – в Курск, Тольятти, Астрахань, Краснодар, Оршу, Могилев, Брест, "
      "Черновцы и Ужгород' (nine rabbis came from Israel this year, to Kursk, Togliatti, ...). The community itself was "
      "set up with FEOR's help about a year before: Lechaim, Jan 2003 (issue 129, https://lechaim.ru/ARHIV/129/fede.htm): "
      "'Исполнился год еврейской общине города Курска' (the Kursk Jewish community turned one), its chairman Boris "
      "Diner, with no rabbi of its own; Zeev Wagner, FEOR's rabbi of the Central Region, came for Chanukah 2002 (issue "
      "130). Year = its first own Chabad rabbi (owner's rule for Russian communities), 2003; the rabbi is not named. " +
      listed('249421') + " LOW (a list in the network's magazine; 2002 if the regional rabbi counts)."),
    e('251504', 2003, 'news', L139, 'low',
      "Lechaim, Nov 2003 (issue 139) " + R + ": 'В Харькове открылась первая Еврейская академия для девочек ... "
      "Программа Академии для обучения девочек рассчитана на шесть лет ... Занятия проходят в синагоге «Бейт Менахем»' "
      "(Kharkov's first Jewish academy for girls opened, a six-year program, classes in the Beit Menachem synagogue). "
      "This listing is the 'Machon' (a girls' seminary) at Pushkinskaya 12, the Beit Menachem synagogue's address; that "
      "it is the same school is a reading, not stated. " + listed('251504') + " LOW."),
    e('332202', 2003, 'news', L139, 'low',
      "Lechaim, Nov 2003 (issue 139) " + R + ": new schools of the Or Avner network opened that school year in 'Уфе, "
      "Пинске, Бобруйске, Караганде, Баку, Тбилиси ...' and 'в Грузии начала работать еврейская школа, в которой сели за "
      "парты 80 учеников' (in Georgia a Jewish school began, 80 pupils). Lechaim, April 2004 (issue 144, "
      "https://lechaim.ru/ARHIV/144/FEDE/01.htm): Chabad's representative in Georgia, Rabbi Avroom Michelashvili, said "
      "'в городе начала работать и еврейская школа' (a Jewish school also began in Tbilisi). ORT's prospectus "
      "(https://prospectus.ort.org/europe-and-fsu/or-avner-and-hana-jewish-school-tbilisi-georgia/) " + R + " says "
      "'Founded in 2005 by Rabbi Meir and Tzipora Kozlovsky' (who came to Tbilisi in 5765, 2005, per chabadtbilisi.ge), so "
      "2005 is when the Kozlovskys took it up; the Or Avner school in Tbilisi itself began in 2003. " + listed('332202') +
      " LOW (two sources differ)."),
    e('481571', 2003, 'news', 'https://lechaim.ru/ARHIV/144/FEDE/01.htm', 'low',
      "Lechaim, April 2004 (issue 144) " + R + ": 'В еврейском детском саду в Тбилиси состоялся фестиваль, посвященный "
      "празднику Пурим. 60 малышей ... В детском саду, открытом в прошлом году движением «Хабад-Любавич»' (Purim at the "
      "Jewish kindergarten in Tbilisi, 60 children; the kindergarten was opened last year, 2003, by Chabad-Lubavitch), "
      "Rabbi Avroom Michelashvili representing Chabad in Georgia. This listing is Chabad's Or Avner kindergarten in "
      "Tbilisi (on the Or Avner campus, 14g Krtsanisi St.); that it is the same kindergarten is a reading. " +
      listed('481571') + " LOW."),
    keep('249349', "Earlier rabbi (Dec 10): Lechaim, Nov 2003 (issue 139, " + L139 + "): at the opening of Bobruisk's new "
         "Jewish secondary school (one of the Or Avner network's 13 new schools that year) were 'председатель совета "
         "Объединения иудейских общин Белоруссии Эдуард Париз ... и раввин Бобруйска Борух Ламдан' (the chairman of the "
         "Union of Religious Jewish Congregations of Belarus and Bobruisk's rabbi, Boruch Lamdan). So a rabbi served "
         "Bobruisk in the network by Sept 2003; when he came was not found, so still no year: by 2003.", by=2003),
])

if __name__ == '__main__':
    dump(B, 'work/founding-years/batches/r9-04.json')
