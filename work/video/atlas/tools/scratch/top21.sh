# all eleven clips, names and lines over the kept map; three lots, four at once at most
cd /home/user/shetachim/work/video/atlas; S=/tmp/claude-0/s/744041121381/scratchpad; C=$S/frozenD; O=$S/rev18; mkdir -p $O
python3 modal_map.py data
python3 modal_map.py top $C $S/map15 $O alter_rebbe mitteler_rebbe
python3 modal_map.py top $C $S/map15 $O rashab frierdiker_rebbe tzemach_tzedek maharash
python3 modal_map.py top $C $S/map15 $O rr1930
python3 modal_map.py top $C $S/map15 $O poland france chicago paris
echo ALLDONE
