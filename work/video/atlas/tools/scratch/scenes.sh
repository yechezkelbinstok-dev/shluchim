# scenes.sh DIR: a sheet of every scene of every clip as the code draws it now (frames in scenes_CLIP.txt), 25 pictures a sheet, 5 across
S=/tmp/claude-0/s/744041121381/scratchpad; cd /home/user/shetachim/work/video/atlas; o=$1; mkdir -p $o; rm -f $o/*.jpg $o/done
python3 - $S > $o/jobs.txt <<'P'
import sys
S=sys.argv[1]; J=[]
for c in 'alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe rr1930 poland france chicago paris'.split():
    F=open(f'{S}/cam/scenes_{c}.txt').read().split(',')
    for k in range(0,len(F),20): print(f'{c}_{k//20} {c}:'+'-'.join(F[k:k+20]) if len(F[k:k+20])!=3 else f'{c}_{k//20} {c}:'+'-'.join(F[k:k+20]+F[k+19:k+20]+F[-1:]))
P
xargs -P 3 -L 1 sh -c 'python3 tools/scratch/newtop.py '$S'/map16 '$o'/$0.jpg 5 512 $1 > '$o'/$0.log 2>&1' < $o/jobs.txt; touch $o/done
