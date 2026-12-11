# The opening: the Alter Rebbe from his birth to Yud-Tes Kislev 5533 (about 58 s)

Moments 1-8 of the caption list, one scene each (`scenes.json`: length, border year, Hebrew and English date, caption(s),
camera on which places and how close, and the marks: a dot with a ring, or a dashed line drawn in). Earlier lines stay as
faint traces (removed Dec 11: each line is gone after its scene). Between scenes the date runs through the years (Hebrew
in gematria from the Hebrew calendar) while the camera moves, longer for bigger gaps. The borders are each scene's year from Cliopatria; the last scene (1772) crossfades to the map after the first
partition, so Liozna passes into the Russian Empire. Same look as ../arrest_1798 (fonts are there).

Build: put data.json and scenes.json into story.html in place of JSON_DATA and SCENES (save as story_built.html, next to
a fonts/ folder), `node render2.js`, then ffmpeg with the music. Output: ../opening_1745_1772.mp4.
