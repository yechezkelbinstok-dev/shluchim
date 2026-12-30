#!/bin/sh
# Vercel: the website's own files into site/, what Vercel publishes (vercel.json). The rest of the repository (the
# research, the data the build works from, the video project's sources) isn't published. Owner, Dec 30: "there's a lot
# of parts of this repository that are not connected to the website. For example, the video project". Kept: the map
# and its pages (web/), the videos page (video/), the davening and chazan clocks, the three files of data/ the growth
# and history pages read, and the drafts the map's menu opens (work/card-preview, work/video). A page that reads a
# file from somewhere else needs it added here.
set -e
rm -rf site
mkdir -p site/data site/work
cp index.html .nojekyll site/
cp -R web video davening chazan site/
cp data/shetach-history.json data/head-photos.json data/world-shetach-history.json site/data/
cp -R work/card-preview work/video site/work/
du -sh site
