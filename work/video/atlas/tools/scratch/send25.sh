S=/tmp/claude-0/s/744041121381/scratchpad; O=$S/send_dec25; mkdir -p $O
src() { [ -f $S/rev19/$1.mp4 ] && echo $S/rev19/$1.mp4 || echo $S/rev18/$1.mp4; }
j() { o=$1; shift; for c in "$@"; do echo "file '$(src $c)'"; done > $S/cam/$o.txt; ffmpeg -v error -y -f concat -safe 0 -i $S/cam/$o.txt -c copy -movflags +faststart $O/$o.mp4; echo $o $(ffprobe -v error -select_streams v -show_entries stream=nb_frames,r_frame_rate,duration,width,height -of csv=p=0 $O/$o.mp4) $(( $(stat -c %s $O/$o.mp4) / 1048576 )) MiB; cat $S/cam/$o.txt; }
j Part_1a_Dec25_1_Alter_Rebbe alter_rebbe
j Part_1a_Dec25_2_Mitteler_Rebbe mitteler_rebbe
j Part_1b_Dec25_Tzemach_Tzedek_to_1929 tzemach_tzedek maharash rashab frierdiker_rebbe
j Part_2a_Dec25_1_1929-1930 rr1930
j Part_2a_Dec25_2_1930-1940 poland
j Part_2b_Dec25_1940-1947 france chicago paris
