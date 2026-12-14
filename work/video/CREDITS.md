# Credits for the film (for the video description)

The owner, Dec 14: "wherever I end up sticking all the other credits from all the other crap we're using, I'll just stick it
there in some description". One list of what the map film is made from; add to it whenever a new source comes in.

## Ready to paste
> Music: "Clear Air - Somewhere Sunny" Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0
> License, http://creativecommons.org/licenses/by/4.0/
>
> Historical borders: CShapes 2.0 (Schvitz, Girardin, Rüegger, Weidmann, Cederman and Gleditsch, "Mapping the
> International System, 1886-2019: The CShapes 2.0 Dataset", Journal of Conflict Resolution, 2022; ETH Zurich);
> Cliopatria (Seshat Global History Databank); "Building the New Order: 1938-1945", Stanford University.
> Pale of Settlement provinces: 1897 Russian census GIS, Heidelberg University.
> Roads of the Russian Empire, 1820s: Imperiia project, Harvard University (Kelly O'Neill).
> Demarcation line, France 1940-42: Département de l'Ain, data.gouv.fr.
> Maps: Natural Earth. Terrain: Terrain Tiles, Mapzen / AWS Open Data.
> Fonts: IBM Plex Sans and IBM Plex Sans Hebrew.

## What each is used for
- **CShapes 2.0** (icr.ethz.ch; data/history-borders-cshapes.geojson, cut by work/history/cut_cshapes.py): the borders of the
  1915 and 1929 maps (and every map from 1886 on), with hand fixes from the other sets (work/history/cshapes_sets.py,
  work/history/CSHAPES.md).
- **Cliopatria** (data/history-borders.topojson): borders before 1886, and what CShapes leaves blank (inland Arabia, Kuwait).
- **Building the New Order: 1938-1945**, Stanford (data/history-borders-ww2.topojson): the 1939 and 1940 maps, and the
  Julian March, the Dodecanese, Memel and Eupen-Malmedy in the CShapes fixes.
- **Heidelberg 1897 census GIS** (data/history-pale-provinces-1897.geojson): the Pale of Settlement; the Austrian zone of 1915.
- **Imperiia, Harvard** (data/roads_1820s): the roads of the 1812 flight.
- **Natural Earth** (public domain): land, lakes, rivers, roads and railroads, the land colours (Natural Earth II), Hatay's
  outline (admin-1).
- **Terrain Tiles, Mapzen / AWS Open Data** (from SRTM, GMTED, ETOPO and others): the relief.
- **data.gouv.fr, Département de l'Ain** (data/history-demarcation-1940.geojson): the 1940 demarcation line.
- **IBM Plex** (fonts/plex): every name and caption.
- **Music**: see work/video/music/CREDITS.md.
- The fronts of 1915 and 1939-40 are our own traces (of the owner's map videos, and of documented town dates); the facts of
  each trip are from the sources written in each clip's notes (work/video/design/journey/README.md).
