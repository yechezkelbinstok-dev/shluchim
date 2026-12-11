# Where the notebook villages are (Dec 11, owner: "they need to be geo-referenced"). Matched by hand against GeoNames
# (download.geonames.org/export/dump/MA.zip, read Dec 11): the book's Hebrew spelling, the Joint's French spelling on the
# 1961-63 tables where there is one, and the district the book names beside it ('-אורזאזאת', '-זאגורא', '-אגדז', ...).
# approx=False: one place of that name (or the Joint's spelling) in the district the book names, or beside the villages
#   listed with it.
# approx=True: placed at the district the book itself names (Zagora, Tinzouline, Dades, Tinghir, Ouarzazate) because the
#   village was not found, or a likely but not certain match; the note says which.
# Not here (no coordinates): tamza, aslin, briza, sde-chaim, ouled-bouamir, lahara, igil-lbayan, younin, tizgin, berfan,
#   achkir, tizgi: no match that could be told apart from the other places of a like name.
GN = 'GeoNames %s'
ZAGORA = (30.33241, -5.8384, 2526452, 'Zagora')
GEO = {
    # (lat, lon, approx, note)
    'talmasla': (30.904, -6.881, False, GN % "11148634 'Talmasla', by Ouarzazate"),
    'tamnougalt': (30.680, -6.388, False, GN % "2596615 'Tamnoûgalt', by Agdz"),
    'aslim-agdz': (30.713, -6.446, False, GN % "2556895 'Asselîm', by Agdz (the book: 'אסלים אגדז')"),
    'rbat-tinzouline': (30.508, -6.102, False, GN % "2538357 'Rebat Tinezouline' (the Joint: \"R'Bat\")"),
    'timsla': (30.580, -6.133, False, GN % "2528143 'Timesla', by Tinzouline, beside Akhellouf (listed with it)"),
    'aklouf': (30.505, -6.068, False, GN % "2558691 'Akhellouf', by Tinzouline (the book: 'אכללוף')"),
    'beni-hayoun': (30.000, -5.550, False, GN % "2555837 'Beni Hayyoum', by Tagounite (the Joint: 'Beni Haroum Tagounite')"),
    'tikirt': (30.954, -7.101, False, GN % "2528351 'Tikirt'"),
    'taourirt-ouarzazate': (30.920, -6.899, False, GN % "2530066 'Tawrirt', the Taourirt quarter of Ouarzazate"),
    'min-dlimibi': (31.100, -7.280, False, GN % "2546175 'Mines de l'Imini' (the book's 'מין דלימיבי' read as 'Mine de l'Imini')"),
    'ait-boudlal': (30.961, -6.747, False, GN % "11148596 'Aït Boudlal', by Ouarzazate (the Joint: 'Ait Boudhal')"),
    'tondout': (31.265, -6.591, False, GN % "2526713 'Toundout'"),
    'imini': (31.100, -7.280, False, GN % "2546178 'Imini' (the Joint: 'Emtartscourt Imini', 'Imini')"),
    'tizi-telouet': (31.289, -7.238, False, GN % "2529019 'Telouet'"),
    'zerktan': (31.445, -7.392, False, GN % "2548313 'Zerkten'"),
    'tagmout': (31.441, -7.364, False, GN % "2531700 'Tagmout', beside Zerkten"),
    'sifa': (31.351, -4.287, False, GN % "2532698 'Qçar As Sifa', in the Tafilalet"),
    'tanant': (31.863, -6.942, False, GN % "2530378 'Tanant'"),
    'kerrando': (32.244, -4.393, False, GN % "2544511 'Kerrandou', on the Ziz"),
    'agouim': (31.156, -7.462, False, GN % "2561449 'Aguim' (Agouim)"),
    'imaounin': (31.286, -7.240, False, GN % "2546376 'Ima Ouniyne', by Telouet (the book: 'ימאונין תלבאת')"),
    'tabougimt': (31.304, -7.212, False, GN % "2532188 'Tabougamt', by Telouet"),
    'igraysh': (31.297, -7.139, False, GN % "2571860 'Ighriys', by Telouet"),
    # likely, not certain
    'ksaat': (31.179, -6.811, True, GN % "10951230 'Ghassat' (Guessat), by Skoura (the Joint: 'Guessat', 'Guesmat'); likely"),
    'ait-zagar': (31.328, -6.655, True, GN % "2558811 'Aït Zarhar' (the tribe's land), beside Toundout (the Joint: 'Ait Zaguar'); likely"),
    'imiguern': (31.213, -6.590, True, GN % "2558175 'Amakchoud' (the book: 'אמכסוד-ימיגראן', Amkessoud of the Imghrane; the Joint: \"Ouv'sscoud\"); likely"),
    'ait-ouzzine': (31.041, -6.041, True, GN % "2556954 'Assaka-n-Aït Ouzzine', by Kelaat M'Gouna; likely"),
    'ibergouchen': (31.336, -6.188, True, GN % "2547556 'Iberkhoussene', by Boumalne Dades; likely"),
    'targa': (31.260, -6.521, True, GN % "2588548 'Aligh n'Targa', by Toundout, beside the villages listed with it; several places are named Targa"),
    'ait-rba': (31.568, -7.198, True, GN % "11354643 'Ait Rbaa' (an area); likely"),
    'ksari': (32.833, -4.398, True, GN % "2544041 'Ksabi', beside Missour (listed with it); the book's 'קסארי' read as Ksabi; likely"),
    'taourirt': (34.407, -2.897, True, GN % "2530048 'Taourirt' (the town in the east), listed with Missour; several places are named Taourirt"),
    # the district the book names
    'tahasint': (30.919, -6.893, True, GN % "2540850 'Ouarzazate': the district the book names ('-אורזאזאת'); the village not found"),
    'lksaba': (30.508, -6.102, True, GN % "2538357 'Rebat Tinezouline': the district the book names ('-תינזולין'); the village not found (the Joint: \"L'Kensa\")"),
    'tilit-dades': (31.380, -5.988, True, GN % "2554322 'Boumalne Dades': the valley the book names ('דאדש'); the village not found (the Joint: 'Tailit', 'Thilit')"),
    'asfalou-tinghir': (31.515, -5.533, True, GN % "2527915 'Tinghir': the district the book names; the village not found there (an 'Asfalou' by Imini, 31.066 -7.143, is another place or this one)"),
    'arwaiat-zagora': ZAGORA[:2] + (True, GN % "2526452 'Zagora': the district the book names; the village not found"),
    'mansouria-zagora': ZAGORA[:2] + (True, GN % "2526452 'Zagora': the district the book names; the village not found"),
    'astour-zagora': ZAGORA[:2] + (True, GN % "2526452 'Zagora': the district the book names; the village not found"),
    'arimimt-zagora': ZAGORA[:2] + (True, GN % "2526452 'Zagora': the district the book names; the village not found (the Joint: 'Aromynat Zagna')"),
}
