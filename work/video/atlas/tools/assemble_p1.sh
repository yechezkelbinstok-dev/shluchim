# Part 1 from the v2 renders: alter_rebbe re-encoded like the joined pieces (in parallel with the joins), each other piece
# blended in from the one before's raw (as soon as both are rendered), seam checks, film_part1.mp4
S=/tmp/claude-0/s/744041121381/scratchpad; R=$S/renders/v2; J=/home/user/shetachim/work/video/design/journey
FL='accurate_rnd+full_chroma_int+bitexact'
cd $S/jw/design
( ffmpeg -v error -y -sws_flags $FL -i $R/alter_rebbe_raw.mp4 -f rawvideo -pix_fmt bgr24 - | ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 60 -i - -sws_flags $FL -vf scale=out_color_matrix=bt601:out_range=tv -colorspace bt470bg -color_range tv -color_primaries bt470bg -color_trc smpte170m -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart $R/alter_rebbe.mp4; echo "enc alter_rebbe exit $? $(date +%H:%M)" ) &
prev=alter_rebbe
for c in mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe; do
  while ! grep -q "^$c exit 0" $R/rqueue.log; do sleep 30; done
  timeout 4000 python3 -I $J/morph_join.py $prev $c $R/${prev}_raw.mp4 $R/${c}_raw.mp4 $R/$c.mp4 > $R/join_$c.log 2>&1; echo "join $c exit $? $(date +%H:%M)"
  prev=$c
done
wait
python3 -I - <<'PY'
import sys, subprocess, tempfile
sys.path.insert(0, '/home/user/shetachim/work/video/design/journey'); import film
import numpy as np
R = '/tmp/claude-0/s/744041121381/scratchpad/renders/v2'
V = [f'{R}/{p}.mp4' for p in ['alter_rebbe', 'mitteler_rebbe', 'tzemach_tzedek', 'maharash', 'rashab', 'frierdiker_rebbe']]
with tempfile.TemporaryDirectory() as T:
    for a, b in zip(V, V[1:] + [f"{R}/rr1930.mp4"]):
        n = int((np.abs(film.frame(a, True, f'{T}/a.png') - film.frame(b, False, f'{T}/b.png')) > 40).sum()); print(f'{a.split("/")[-1]} -> {b.split("/")[-1]}: {n} px differ')
    open(f'{T}/l.txt', 'w').writelines(f"file '{v}'\n" for v in V)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/l.txt', '-c', 'copy', '-movflags', '+faststart', f'{R}/film_part1.mp4'], check=True)
PY
ffprobe -v error -show_entries format=duration -of csv=p=0 $R/film_part1.mp4
echo P1_DONE $(date +%H:%M)
