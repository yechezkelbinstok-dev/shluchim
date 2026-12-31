# one stretch, all of it: bash part.sh PART CLIP FROM TO TAG PREV_TAG|- "autotowns args" "autoland args|none"
S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex; P=$1 C=$2 A=$3 B=$4 T=$5 V=$6; W=$S/w/p; mkdir -p $W; q(){ grep -v "Font\|^push\|names pl"; }
C0=$(python3 -c "import json; print(json.load(open('names_plan/part$P.json'))['clips']['$C']['from'])"); AREA=$(case $C in alter*|mitt*|tzem*|mahar*|rash*|frier*) echo east;; *) echo west;; esac)
[ "$V" = - ] && PV= || PV="$W/o_$V.json"
timeout 100 python3 $S/w/autotowns.py $C $A $B $W/w_$T.json $PV $([ -n "$PV" ] && echo join=1) "$7" ${9:+"$9"} ${10:+"${10}"} ${11:+"${11}"} 2>&1 | q | tail -1 | cut -c1-500
[ "$8" = none ] || timeout 110 python3 $S/w/autoland.py $P $C $A $B $W/w_$T.json $8 2>&1 | q | grep -v "no room\|no land" | cut -c1-600
timeout 115 python3 $S/w/whole.py $C $A $B $W/w_$T.json $W/o_$T.json 2>&1 | q | grep -v "{}$" > $W/l_$T; sed -n '/REGION/p;/towns$/,/left out/p' $W/l_$T | cut -c1-150
timeout 60 python3 $S/w/frames.py $C $C0 $A $B $W/w_$T.json 2>&1 | grep -i "error"; timeout 60 python3 $S/w/putw.py $P $C0 $A $B $W/w_$T.json $W/o_$T.json $AREA $C 2>&1 | q | tail -1 | cut -c1-300
