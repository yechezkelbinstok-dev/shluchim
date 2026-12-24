# grab.sh VIDEO SECONDS OUT.png  — exact frame (decodes from start of nearest keyframe, accurate)
ffmpeg -v error -y -i "$1" -vf "select=eq(n\,$(python3 -c "print(round($2*60))"))" -vsync 0 -frames:v 1 "$3"
