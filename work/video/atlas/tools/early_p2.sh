# Part 2 sooner: render only the world clip's frames 0..1162 (Yud Shevat is frame 1102) with one extra worker, next to the
# full world render (which keeps going for Part 3). Outputs in renders/early/, so finish_p2.sh's later files don't clash.
R=/tmp/claude-0/s/744041121381/scratchpad/renders; E=$R/early; J=/home/user/shetachim/work/video/design/journey
cd /tmp/claude-0/s/744041121381/scratchpad/jw/design; export NODE_PATH=$(npm root -g)
echo "head render start $(date +%H:%M)"
CLIP=world FA=0 FB=1162 node /tmp/claude-0/s/744041121381/scratchpad/render_range.cjs $E/world_head_raw.mp4 1 > $E/head.log 2>&1; echo "head render exit $? $(date +%H:%M)"
[ -s $E/world_head_raw.mp4 ] || { echo HEAD_FAILED; exit 1; }
while pgrep -f render_p2.sh > /dev/null; do sleep 30; done; echo "other joins over $(date +%H:%M)"
timeout 3000 python3 -I $J/morph_join.py paris world $R/paris.mp4 $E/world_head_raw.mp4 $E/world_head.mp4 > $E/join.log 2>&1; echo "join exit $?"
ENC="-sws_flags accurate_rnd+full_chroma_int+bitexact -colorspace bt470bg -color_range tv -color_primaries bt470bg -color_trc smpte170m -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart"
ffmpeg -v error -y -i $E/world_head.mp4 -vf "trim=end_frame=1102,setpts=PTS-STARTPTS" $ENC $E/world_part2.mp4; echo "cut $?"
python3 -I - <<'PY'
import sys, subprocess, tempfile
sys.path.insert(0, '/home/user/shetachim/work/video/design/journey'); import film
import numpy as np
R = '/tmp/claude-0/s/744041121381/scratchpad/renders'
V = [f'{R}/{p}.mp4' for p in ['rr1930', 'poland', 'france', 'chicago', 'paris']] + [f'{R}/early/world_part2.mp4']
bad = []
with tempfile.TemporaryDirectory() as T:
    for va, vb in zip(V, V[1:]):
        n = int((np.abs(film.frame(va, True, f'{T}/a.png') - film.frame(vb, False, f'{T}/b.png')) > 40).sum())
        print(f'{va.split("/")[-1]} -> {vb.split("/")[-1]}: {n} px differ'); bad += [vb] if n > 200 else []
    n = int((np.abs(film.frame(f'{R}/frierdiker_rebbe.mp4', True, f'{T}/a.png') - film.frame(V[0], False, f'{T}/b.png')) > 40).sum())
    print(f'Part 1 end -> rr1930: {n} px differ')
    open(f'{T}/l.txt', 'w').writelines(f"file '{v}'\n" for v in V)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/l.txt', '-c', 'copy', '-movflags', '+faststart', f'{R}/early/film_part2.mp4'], check=True)
print('SEAMS BAD: ' + '; '.join(bad) if bad else 'seams ok')
PY
ffprobe -v error -show_entries format=duration -of csv=p=0 $E/film_part2.mp4
echo EARLY_DONE $(date +%H:%M)
