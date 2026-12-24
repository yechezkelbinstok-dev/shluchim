# Finish Part 2 after the world render (node pid 27224, no time limit now): join world from paris, cut at Yud Shevat, assemble.
R=/tmp/claude-0/s/744041121381/scratchpad/renders; J=/home/user/shetachim/work/video/design/journey
cd /tmp/claude-0/s/744041121381/scratchpad/jw/design
while pgrep -f render_p2.sh > /dev/null; do sleep 30; done; echo "p2 script over $(date +%H:%M)"
while kill -0 27224 2>/dev/null; do sleep 60; done; echo "world node over $(date +%H:%M)"
grep -q '^done' $R/world.log && [ -s $R/world_raw.mp4 ] || { echo "WORLD RENDER FAILED"; tail -5 $R/world.log; exit 1; }
timeout 3000 python3 -I $J/morph_join.py paris world $R/paris.mp4 $R/world_raw.mp4 $R/world.mp4 > $R/join_world.log 2>&1; echo "join world exit $?"
YS=$(python3 -I -c "
import json, datetime as dt, numpy as np
D = np.array(json.load(open('out/world_clip.json'))['frames']['date'], dtype=np.int64)
print(int(np.searchsorted(D, int(dt.datetime(1950, 1, 28, 8, tzinfo=dt.timezone.utc).timestamp() * 1000))))")
echo "YS frame $YS"
ENC="-sws_flags accurate_rnd+full_chroma_int+bitexact -colorspace bt470bg -color_range tv -color_primaries bt470bg -color_trc smpte170m -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart"
ffmpeg -v error -y -i $R/world.mp4 -vf "trim=end_frame=$YS,setpts=PTS-STARTPTS" $ENC $R/world_part2.mp4; echo "cut a $?"
ffmpeg -v error -y -i $R/world.mp4 -vf "trim=start_frame=$YS,setpts=PTS-STARTPTS" $ENC $R/world_part3.mp4; echo "cut b $?"
python3 -I - <<'PY'
import sys, subprocess, tempfile
sys.path.insert(0, '/home/user/shetachim/work/video/design/journey'); import film
import numpy as np
R = '/tmp/claude-0/s/744041121381/scratchpad/renders'
P = ['rr1930', 'poland', 'france', 'chicago', 'paris', 'world_part2']; V = [f'{R}/{p}.mp4' for p in P]
bad = []
with tempfile.TemporaryDirectory() as T:
    for a, b, va, vb in zip(P, P[1:], V, V[1:]):
        n = int((np.abs(film.frame(va, True, f'{T}/a.png') - film.frame(vb, False, f'{T}/b.png')) > 40).sum())
        print(f'{a} -> {b}: {n} px differ'); bad += [f'{a}->{b}'] if n > 200 else []
    open(f'{T}/l.txt', 'w').writelines(f"file '{v}'\n" for v in V)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/l.txt', '-c', 'copy', '-movflags', '+faststart', f'{R}/film_part2.mp4'], check=True)
print('SEAMS BAD: ' + '; '.join(bad) if bad else 'seams ok')
PY
ffprobe -v error -show_entries format=duration -of csv=p=0 $R/film_part2.mp4 $R/world_part3.mp4
echo FINISH_DONE $(date +%H:%M)
