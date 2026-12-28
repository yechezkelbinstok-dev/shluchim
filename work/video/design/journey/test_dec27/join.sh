#!/bin/bash
# the three excerpts, one after another, a dissolve of 0.4 s between them
S=/tmp/claude-0/s/744041121381/scratchpad; P=$S/ex_out2/pieces; cd $S/ex_out2
printf "file '%s'\n" $P/alter_rebbe.00000.mp4 $P/alter_rebbe.00500.mp4 $P/alter_rebbe.01000.mp4 > a.txt
printf "file '%s'\n" $P/alter_rebbe.11500.mp4 $P/alter_rebbe.12000.mp4 $P/alter_rebbe.12500.mp4 > b.txt
printf "file '%s'\n" $P/rr1930.08000.mp4 $P/rr1930.08500.mp4 > c.txt
ffmpeg -y -v error -f concat -safe 0 -i a.txt -f concat -safe 0 -i b.txt -f concat -safe 0 -i c.txt -filter_complex \
"[0:v]trim=start_frame=0:end_frame=1084,setpts=PTS-STARTPTS,settb=1/60,fps=60[a];[1:v]trim=start_frame=324:end_frame=1120,setpts=PTS-STARTPTS,settb=1/60,fps=60[b];[2:v]trim=start_frame=200:end_frame=872,setpts=PTS-STARTPTS,settb=1/60,fps=60[c];[a][b]xfade=transition=fade:duration=0.4:offset=17.666667[ab];[ab][c]xfade=transition=fade:duration=0.4:offset=30.533333[v]" \
-map "[v]" -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart Test_3_scenes_v5.mp4
ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets,r_frame_rate,width,height,duration -of csv=p=0 Test_3_scenes_v5.mp4; ls -la Test_3_scenes_v5.mp4
