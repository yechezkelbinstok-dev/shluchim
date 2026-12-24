R=/tmp/claude-0/s/744041121381/scratchpad/renders; cd /tmp/claude-0/s/744041121381/scratchpad/jw/design; export NODE_PATH=$(npm root -g)
for c in rr1930 poland france chicago paris world; do
  s=$(date +%s); echo "== $c start $(date +%H:%M)"
  timeout 6000 python3 -I journey.py $c > out/build_$c.log 2>&1 || { echo "BUILD FAILED $c"; continue; }
  CLIP=$c timeout 20000 node render_journey.js $R/${c}_raw.mp4 3 > $R/$c.log 2>&1; echo "$c exit $? $(( $(date +%s) - s )) s"
done
# joins: each piece blended in from the one before (rr1930 from frierdiker_rebbe, Part 1's last)
prev=frierdiker_rebbe
for c in rr1930 poland france chicago paris world; do
  timeout 3000 python3 -I /home/user/shetachim/work/video/design/journey/morph_join.py $prev $c $R/$prev.mp4 $R/${c}_raw.mp4 $R/$c.mp4 > $R/join_$c.log 2>&1; echo "join $c exit $?"
  prev=$c
done
echo JOINS_DONE $(date +%H:%M)
# Part 2 ends at Yud Shevat 5710 (the world clip's caption, 1950-01-28T08:00, frame YS); Part 3 starts there
YS=$(python3 -I -c "
import json, datetime as dt, numpy as np
D = np.array(json.load(open('out/world_clip.json'))['frames']['date'], dtype=np.int64)
print(int(np.searchsorted(D, int(dt.datetime(1950, 1, 28, 8, tzinfo=dt.timezone.utc).timestamp() * 1000))))")
echo "YS frame $YS"
ENC="-sws_flags accurate_rnd+full_chroma_int+bitexact -colorspace bt470bg -color_range tv -color_primaries bt470bg -color_trc smpte170m -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart"
ffmpeg -v error -y -i $R/world.mp4 -vf "trim=end_frame=$YS,setpts=PTS-STARTPTS" $ENC $R/world_part2.mp4; echo "cut a $?"
ffmpeg -v error -y -i $R/world.mp4 -vf "trim=start_frame=$YS,setpts=PTS-STARTPTS" $ENC $R/world_part3.mp4; echo "cut b $?"
echo CUT_DONE $(date +%H:%M)
