# sp.sh CLIP...: the spikes that are not the date's, the dot's or a line's own
for c in "$@"; do awk -v c=$c 'NR>1 && !($5<620 && $6<190) && $4<2.2 && $3>9 {print c,$0}' f15_$c.txt; done
