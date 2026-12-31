# clip.sh NAME CLIP:FROM-TO ... : pieces joined to one mp4 (whole pieces trimmed), checked
S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex_out4; N=$1; shift; : > $N.txt; A=; T=0
for r in "$@"; do c=${r%%:*}; q=${r#*:}; a=${q%-*}; b=${q#*-}; p=$((a/500*500)); [ -z "$A" ] && A=$((a-p)); while [ $p -lt $b ]; do echo "file 'pieces/$(printf "%s.%05d" $c $p).mp4'" >> $N.txt; p=$((p+500)); done; T=$((T+b-a)); done
bash $S/w/enc.sh $N.txt $A $((A+T)) $N.mp4 2>&1 | tail -1; ffprobe -v error -select_streams v -count_packets -show_entries stream=width,height,r_frame_rate,nb_read_packets -of csv=p=0 $N.mp4; echo wanted $T; ls -la $N.mp4 | awk '{print $5}'; timeout 100 python3 $S/w/spk.py $S/ex_out4/$N.mp4 2>&1 | tail -4 | cut -c1-300
