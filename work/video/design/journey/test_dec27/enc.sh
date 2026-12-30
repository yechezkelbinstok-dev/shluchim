# bash enc.sh LIST FROM TO OUT : joins pieces, exactly these frames
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $1 -vf "trim=start_frame=$2:end_frame=$3,setpts=PTS-STARTPTS,fps=60" -frames:v $(($3-$2)) -c:v libx264 -preset faster -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $4 && echo ok $4
