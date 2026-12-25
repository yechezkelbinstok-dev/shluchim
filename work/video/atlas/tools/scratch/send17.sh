S=/tmp/claude-0/s/744041121381/scratchpad; R=$S/rev17; O=$S/send_new
j() { o=$1; shift; for c in "$@"; do echo "file '$R/$c.mp4'"; done > $S/cam/$o.txt; ffmpeg -v error -y -f concat -safe 0 -i $S/cam/$o.txt -c copy -movflags +faststart $O/$o.mp4; ffprobe -v error -select_streams v -show_entries stream=nb_frames,r_frame_rate,duration,width,height -of csv=p=0 $O/$o.mp4; }
j Part_1a_new_Alter_and_Mitteler_Rebbe alter_rebbe mitteler_rebbe
j Part_1b_new_Tzemach_Tzedek_to_1929 tzemach_tzedek maharash rashab frierdiker_rebbe
j Part_2a_new_1929-1940 rr1930 poland
j Part_2b_new_1940-1947 france chicago paris
ls -la $O/Part_*.mp4
