# Part 2 (and Part 3) from the v2 renders: joins (each from the piece before's last picture; rr1930 from frierdiker_rebbe's
# as Part 1 now ends, the one its names were planned from), the world cut at Yud Shevat (frame 1102), the films, seam checks
S=/tmp/claude-0/s/744041121381/scratchpad; R=$S/renders/v2; J=/home/user/shetachim/work/video/design/journey
cd $S/jw/design
for c in rr1930 poland france chicago paris; do while ! grep -q "^$c exit 0" $R/rqueue.log; do sleep 30; done; done
while ! grep -q "^world exit 0" $R/world_v2.log; do sleep 30; done
echo "all rendered $(date +%H:%M)"
prev_v=$S/renders/frierdiker_rebbe.mp4; prev=frierdiker_rebbe
for c in rr1930 poland france chicago paris world; do
  timeout 3000 python3 -I $J/morph_join.py $prev $c $prev_v $R/${c}_raw.mp4 $R/$c.mp4 > $R/join_$c.log 2>&1; echo "join $c exit $?"
  prev=$c; prev_v=$R/${c}_raw.mp4
done
ENC="-sws_flags accurate_rnd+full_chroma_int+bitexact -colorspace bt470bg -color_range tv -color_primaries bt470bg -color_trc smpte170m -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart"
YS=$(python3 -I -c "
import json, datetime as dt, numpy as np
D = np.array(json.load(open('out/world_clip.json'))['frames']['date'], dtype=np.int64)
print(int(np.searchsorted(D, int(dt.datetime(1950, 1, 28, 8, tzinfo=dt.timezone.utc).timestamp() * 1000))))"); echo "YS $YS"
ffmpeg -v error -y -i $R/world.mp4 -vf "trim=end_frame=$YS,setpts=PTS-STARTPTS" $ENC $R/world_part2.mp4; echo "cut a $?"
ffmpeg -v error -y -i $R/world.mp4 -vf "trim=start_frame=$YS,setpts=PTS-STARTPTS" $ENC $R/film_part3.mp4; echo "cut b $?"
python3 -I - <<'PY'
import sys, subprocess, tempfile
sys.path.insert(0, '/home/user/shetachim/work/video/design/journey'); import film
import numpy as np
R = '/tmp/claude-0/s/744041121381/scratchpad/renders/v2'
V = [f'{R}/{p}.mp4' for p in ['rr1930', 'poland', 'france', 'chicago', 'paris', 'world_part2']]
with tempfile.TemporaryDirectory() as T:
    for a, b in zip(['/tmp/claude-0/s/744041121381/scratchpad/renders/frierdiker_rebbe.mp4'] + V, V):
        n = int((np.abs(film.frame(a, True, f'{T}/a.png') - film.frame(b, False, f'{T}/b.png')) > 40).sum()); print(f'{a.split("/")[-1]} -> {b.split("/")[-1]}: {n} px differ')
    open(f'{T}/l.txt', 'w').writelines(f"file '{v}'\n" for v in V)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/l.txt', '-c', 'copy', '-movflags', '+faststart', f'{R}/film_part2.mp4'], check=True)
PY
ffprobe -v error -show_entries format=duration -of csv=p=0 $R/film_part2.mp4 $R/film_part3.mp4
echo P2_DONE $(date +%H:%M)
