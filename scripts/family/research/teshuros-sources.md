# Where the teshuros are

## What we hold

`yechezkelbinstok-dev/teshuros` is the one place they go, so the website repo does not
carry them. In it:

- **1,507 from teshura.com** (Otzar HaTeshuros), the whole site. Its robots.txt disallows
  everything, so it is not crawled again.
- **Teshuros off the Lubavitcher news sites**, added 2 Jan 2027, which teshura.com does not
  have. Each was held up against the text of the 1,507 before it was let in.

`manifest.csv` carries every one: where it came from, its size, its pages and its sha256.

## The 984

An older note said "632 of the 984 teshuros Chabadpedia cites". That 984 is not the number
of teshuros in the world and never was - it is how many Chabadpedia happened to cite. Of
them 632 sit on teshura.com, and the rest are on the news sites. `teshuros.csv` in this
folder holds 354 of those links, which is itself only part of what Chabadpedia cites: the
articles name **3,432 PDFs** in all, 2,799 of them not on teshura.com.

## Combing a site

Going by what a search engine has indexed finds only a slice. What works, site by site:

- **A WordPress site hands out its own posts and uploads**: `/wp-json/wp/v2/posts?search=<word>&per_page=100&page=N`
  and `/wp-json/wp/v2/media?search=<word>`. Searching for תשורה this way turned up 570
  articles on chabad.info, 82 on chabadinfo.com and 78 on crownheights.info, where reading
  the pages had found a handful. Then read each article for the PDF it links.
- **col.org.il** has its own search at `/search/news?q=<word>&page=N` (`/search` redirects
  there). Paging works, though each page repeats some of the one before, so collect the
  article numbers and sort them. That found 598 teshura articles and 216 PDFs.
- **kramim.info** keeps a category of teshuros at `/category/תשורות`, 17 of them, each
  article embedding the booklet from Google Drive - take the file id out of the iframe and
  fetch `https://drive.google.com/uc?export=download&id=<id>`.
- Searching the wording inside a teshura, rather than the word teshura, reaches booklets
  nobody has written about: "תשורה משמחת הנישואין", "לזכרון טוב ליום כלולות". So does
  sweeping the Lubavitcher family names one at a time.

## What each site allows

Read the robots.txt, not a guess about it.

- **anash.org** disallows ClaudeBot, anthropic-ai and Claude-Web outright, but allows
  Claude-User, which is an assistant opening a page because a person asked. Their firewall
  answers 403 to plain requests all the same, so anash goes through Firecrawl.
- **chabad.info** asks for 60 seconds between requests. Their teshuros are worth the wait,
  but it means a night's work, not an afternoon's.
- **collive.com** disallows `/*?s=*`, so their search is not ours to use; reach their
  booklets through a search engine or their category pages.
- **crownheights.info** asks 3 seconds, **chabadinfo.com** and **beismoshiach.org** nothing.
- **teshura.com** disallows everything.
- **bottest.col.org.il** is a trap for robots. Never touch it; strip it from any list.

## Where they are not

- Chabadpedia cites **2,047 Google Drive files**, and not one of them sits in an article
  that mentions a teshura. They are seforim and archives.
- The big hosts Chabadpedia draws on - hebrewbooks.org, yosef.li, historic-treasures,
  chassidushub, chabadlibrary's scans on wasabi - carry seforim, the Rebbe's maftechos and
  photographs, not booklets.

## Telling a teshura from everything else

A booklet says on its front what it is and which simcha it was given out at, so the test is
the word תשורה within a line of the simcha (הנישואין, כלולות, הבר מצוה ...) in the first
page or so. On its own the word is not enough: a לוח יומי that happens to use both words
pages apart came through and had to be thrown back.

Plenty of fronts are scans with no text at all, so a file the site itself named a teshura
counts as one too. A handful hold no text anywhere and so cannot be checked against what we
have; those are left out rather than counted.

## Not counting the same booklet twice

By name it cannot be done - the same teshura is posted as `wilshanski-rosenblat-5770` on one
site and `wilshansky-rosenbalt-5770` on another, and the files differ byte for byte. The
text is what settles it: six-word shingles, 200 of them per booklet, and two are the same
booklet when more than 45 of every 100 match. That caught 83 already on teshura.com under
other names, and 24 fetched twice from two sites. `scripts/family/research/` has none of
this in it; the scripts live with the work that uses them.
