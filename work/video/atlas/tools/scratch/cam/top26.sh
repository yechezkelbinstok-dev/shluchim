# note 283: all eleven clips, names and lines over the kept map; several runs side by side
S=/tmp/claude-0/s/744041121381/scratchpad; cd /home/user/shetachim/work/video/atlas; C=$S/frozenN; M=$S/map16; O=$S/rev20; mkdir -p $O; rm -f $S/cam/top26.*.log
python3 modal_map.py data > $S/cam/top26.data.log 2>&1
n=0; for g in "alter_rebbe" "mitteler_rebbe tzemach_tzedek maharash" "rashab" "frierdiker_rebbe" "rr1930" "poland chicago" "france" "paris"; do n=$((n+1)); echo "$n $g"; done | xargs -P 4 -L 1 sh -c 'n=$0; python3 modal_map.py top '$C' '$M' '$O' "$@" > '$S'/cam/top26.$n.log 2>&1'
echo ALLDONE > $S/cam/top26.done.log
