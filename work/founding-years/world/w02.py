# Batch w-02 (Dec 9): the world outside Israel, the listings still without a real year after w-01 (528 of them).
# Owner: "I NEED REAL FUCKIMG FINDS ... THE ENTIRE WORLD" and "just date the rest". Sources this round: the free news
# archives searched through their WordPress APIs by director and city (COLlive, CrownHeights.info, Lubavitch.com,
# Chabad Info English), Merkos's lists of new shluchim receiving seed grants, Chabadpedia's biographies of shluchim by
# country (318, fetched through Firecrawl), and web searches. Every quote below was read on its page.
#   python3 -I work/founding-years/world/w02.py  -> work/founding-years/batches/w-02.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import e, keep, who, listed, dump

CH = "(read Dec 9 through its WordPress API, the quote checked in the post's text)"
GRANTS = ('https://crownheights.info/chabad-news/905364/35-new-shluchim-receive-grants-fulfilling-the-rebbes-vision-on-'
          'his-123rd-birthday/')
GRANTS_N = ("CrownHeights.info, 9 Apr 2025, '35 New Shluchim Receive Grants, Fulfilling the Rebbe's Vision on His 123rd "
            f"Birthday' ({GRANTS}) {CH}: Merkos announces 'the next round of thirty-five new Shluchim couples who will be "
            "supported with seed grants', 'to help establish new Chabad centers'; 'many of the couples have already begun "
            "laying down roots'. In its list of the new shluchim: ")

B = dict([
    e('6518150', 2024, 'stated', 'https://crownheights.info/chabad-news/888680/with-chabads-arrival-andorra-gets-its-first-rabbi/',
      'high',
      "Chabad.org News (Mendel Super), on CrownHeights.info 2 Dec 2024, 'With Chabad's Arrival, Andorra Gets Its First "
      "Rabbi' (https://crownheights.info/chabad-news/888680/) " + CH + ": 'the tiny principality of Andorra is making "
      "Jewish history this month as Rabbi Kuty Kalmenson, his wife Rochel, and their five children arrive to establish "
      "the nation's first permanent rabbinic presence, establishing Chabad-Lubavitch of Andorra.' COLlive ran 'New "
      "Shluchim to Andorra' on 4 Dec 2024. " + listed('6518150') + " (put up ahead of the move). HIGH (a dated report "
      "of the opening, the same year as the listing).",
      [who('Rabbi Yekutiel (Kuty) Kalmenson', 'founder', 2024), who('Rochel Kalmenson', 'founder', 2024)],
      date='2024-12'),
    e('7420823', 2025, 'first-mention', GRANTS, 'low',
      GRANTS_N + "'Rabbi Pinny & Mrs. Shterny Spiero – Chabad of Alkmaar, Alkmaar, The Netherlands'. So a new center "
      "being set up in 2025 (Anash.org also reported them introduced as the newest shluchim to Alkmaar at the "
      "Netherlands' Hey Teves kinus, not readable here). " + listed('7420823') + " LOW (a list of new couples, not a "
      "report of the opening; they may have begun late in 2024).",
      [who('Rabbi Pinny Spiero', 'founder'), who('Shterny Spiero', 'founder')]),
    e('6637583', 2024, 'first-mention', GRANTS, 'low',
      GRANTS_N + "'Rabbi Lipa & Mrs. Heni Gurewitz – Chabad of Part D.ieu, Lyon, France' (the listing's Rabbi Eliezer "
      "Gurewitz). " + listed('6637583') + " So a new center, running by November 2024. LOW (a list of new couples; "
      "the year is the listing's, as they were new in April 2025 and listed in Nov 2024).",
      [who('Rabbi Eliezer (Lipa) Gurewitz', 'founder'), who('Heni Gurewitz', 'founder')]),
    e('176735', 2003, 'stated', 'https://mikveh.blogspot.com/2006/07/chabad-stakes-claim-in-china.html', 'low',
      "Larry Luxner, 'Chabad stakes claim in China', July 2006 (reprinted on the 'Lubavitch In the News' blog, 14 July "
      "2006, https://mikveh.blogspot.com/2006/07/chabad-stakes-claim-in-china.html; read Dec 9, plain fetch, the quote "
      "checked on the page): 'Chabad of Guangzhou is only three years old'; 'Israeli-born Rabbi Eliyahu Rozenberg was "
      "sent to Guangzhou less than a year ago'. So begun about 2003, before Rabbi Rozenberg (2005-06). " +
      listed('176735') + " LOW (an age in a later article, so about 2003; the founder is not named).",
      [who('Rabbi Eliyahu Rozenberg', 'director', 2005)]),
    e('extra-fr-le-cannet', 2014, 'stated', 'https://www.lubavitch.com/despite-emigration-a-jewish-center-opens-in-france/',
      'medium',
      "Lubavitch.com, 2 May 2018, 'Despite Emigration, A Jewish Center Opens in France' (https://www.lubavitch.com/"
      "despite-emigration-a-jewish-center-opens-in-france/) " + CH + ": 'In 2014 the Matusofs appointed Rabbi Levi "
      "Gourevitch and his wife Mouchka to begin running activities for Le Cannet's growing Jewish community'; the Chabad "
      "house and synagogue, Le Cannet's first, was inaugurated on 22 April 2018 (new premises, not its start). Not on "
      "chabad.org. MEDIUM (one later source, Chabad's own news service).",
      [who('Rabbi Levi Gourevitch', 'founder', 2014), who('Mouchka Gourevitch', 'founder', 2014)]),
    e('464530', 2006, 'stated', 'https://crownheights.info/shlichus/38897/welcoming-frances-very-first-chabad-on-campus/',
      'low',
      "Chabad.org (Karen Schwartz), on CrownHeights.info 9 Nov 2011, 'Welcoming France's Very First Chabad on Campus' "
      "(https://crownheights.info/shlichus/38897/) " + CH + ": the Chabad House 'which Chabad-Lubavitch Rabbi Levi and "
      "Bracha Mimoun opened just four months ago in the southern Paris suburb of Sceaux' (July 2011, its premises); "
      "'Levi Mimoun ... has been involved with Sceaux's residents ... for several years. He first came with a friend for "
      "Chanukah four years ago and reached out to area Jews.' Four years before Nov 2011 is Chanukah 2007, but the "
      "chabad.org listing with him went up on Jan 8 2007, so his first Chanukah there was most likely 2006. "
      "Chabadpedia (his article) has the couple settling in Sceaux after their wedding in 5769 (2008-09). LOW (an "
      "approximate 'years ago', reconciled with the listing date).",
      [who('Rabbi Levi Mimoun', 'founder', 2006), who('Bracha Mimoun', 'founder')]),
    e('890052', 2009, 'stated',
      'https://www.chabad.org/news/article_cdo/aid/909707/jewish/Worlds-Newest-Ritual-Bath-Dedicated-in-Colorado.htm',
      'medium',
      "Chabad.org News, 27 May 2009, 'World's Newest Ritual Bath Dedicated in Colorado' (https://www.chabad.org/news/"
      "article_cdo/aid/909707/) (read Dec 9 through Firecrawl, the quote checked on the page): 'Jewish residents of "
      "Colorado Springs ... celebrated the opening of the world's newest ritual bath'; 'Dedicated on May 17, the new "
      "Mikveh Mei Menachem in Colorado Springs'. The Intermountain Jewish News, 14 Aug 2008, 'Community Profile: "
      "Colorado Springs' mikveh' (https://www.ijn.com/community-profile-colorado-springs-mikveh/) (read Dec 9 through "
      "Firecrawl, the quote checked on the page): 'A soon-to-be completed mikveh in Colorado Springs'; 'All that is "
      "about to change when enough rain falls to enable Mikveh Mei Menachem to open its doors' (the pouring was in May "
      "2008). " + listed('890052') + " (ten days before the dedication). MEDIUM (opening celebrated May 2009; it may "
      "have been usable from late 2008, once the rain came).",
      [who('Rabbi Moshe Liberow', 'director'), who('Zeldy Liberow', 'director')], date='2009-05'),
    e('214174', 2003, 'stated', 'https://www.lubavitch.com/jewish-school-opens-in-beijing/', 'high',
      "Lubavitch.com, 28 Aug 2003, 'Jewish School Opens in Beijing' (https://www.lubavitch.com/jewish-school-opens-in-"
      "beijing/) " + CH + ": 'Chabad-Lubavitch of Beijing opened Ganenu, a Jewish preschool/kindergarten directed by "
      "Mrs. Dini Freundlich, who with her husband, Rabbi Shimon Freundlich are responsible for Chabad's youth programs "
      "in Beijing.' The listing's director is Mrs. Dini Freundlich; the MAC middle school in its name was added later. "
      + listed('214174') + " HIGH (a report of the opening at the time).",
      [who('Dini Freundlich', 'founder', 2003), who('Rabbi Shimon Freundlich', 'founder', 2003)], date='2003-08'),
    e('3423075', 2000, 'stated', 'https://fjc-fsu.org/odessas-orphans-like-my-own-children/', 'medium',
      "The Federation of Jewish Communities of the CIS, 29 Oct 2019, 'Odessa's Orphans – Like My Own Children' "
      "(https://fjc-fsu.org/odessas-orphans-like-my-own-children/) " + CH + ": 'Aleksandra Zyeva was two years old when "
      "she was brought to the Mishpacha Orphanage in Odessa, Ukraine in 2000'; 'Since it opened its doors eighteen years "
      "ago, Mishpacha has cared for 285 boys and girls'. Chabad.org (Mendel Super), on CrownHeights.info 18 Sep 2022 "
      "(https://crownheights.info/chabad-news/790789/) " + CH + ": 'Wolff and her husband, Rabbi Avraham Wolff, have "
      "operated an orphanage in Odessa since 2000'. (The federation's 'From Heartbreak to Hope', 21 Dec 2016, has the "
      "Wolffs first meeting the problem of abandoned children in summer 2001.) " + listed('3423075') + " MEDIUM (two "
      "later accounts agree on 2000; a third points to 2001).",
      [who('Rabbi Avraham Wolff', 'founder', 2000), who('Chaya Wolff', 'founder', 2000)]),
])

if __name__ == '__main__':
    dump(B, 'work/founding-years/batches/w-02.json')
