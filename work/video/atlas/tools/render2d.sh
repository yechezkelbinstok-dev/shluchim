# Part 2's review copy in pieces of 1500 frames; a finished piece is kept: run again to go on
cd /tmp/claude-0/s/744041121381/scratchpad/review; W=${1:-3}; : > part2.txt
for c in rr1930 poland france chicago paris; do n=$(cat $c.n 2>/dev/null || (cd ../frozen4 && python3 -c "
import film; film.at.Atlas=lambda a:None; film.FRONTS={}; print(len(film.Film('$c').date))" 2>/dev/null | tail -n 1 | tee ../review/$c.n))
  for a in $(seq 0 3000 $((n-1))); do b=$((a+3000)); f=$c.$(printf %05d $a).mp4
    [ -s $f.ok ] || { python3 ../frozen4/clip.py $c $a $b $f $W > $f.log 2>&1 && echo ok > $f.ok; }
    echo "file '$PWD/$f'" >> part2.txt
  done
done
ffmpeg -y -v error -f concat -safe 0 -i part2.txt -c copy -movflags +faststart part2.mp4 && echo DONE > part2.done
