S=/tmp/claude-0/s/744041121381/scratchpad; cd /home/user/shetachim/work/video/atlas; C=$S/frozenF; M=$S/map16; O=$S/rev19
python3 modal_map.py top $C $M $O poland france chicago paris
python3 modal_map.py top $C $M $O rr1930
while ! grep -q MMDONE $S/cam/mm.log; do sleep 5; done
for k in 05500 06000 06500 07000; do rm -f $O/pieces/rashab.$k.mp4; done; rm -f $O/rashab.mp4
python3 modal_map.py top $C $M $O rashab
echo ALLDONE
