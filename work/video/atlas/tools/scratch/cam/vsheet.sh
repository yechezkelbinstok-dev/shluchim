# vsheet.sh VIDEO OUT.jpg FROM STEP COUNT COLS WIDTH : frames of a finished clip on one sheet
ffmpeg -v error -y -ss $(python3 -c "print($3/60)") -i $1 -vf "select='not(mod(n\,$4))',scale=$7:-1,tile=$6x$(( ($5 + $6 - 1) / $6 ))" -frames:v 1 -fps_mode passthrough -q:v 3 $2
