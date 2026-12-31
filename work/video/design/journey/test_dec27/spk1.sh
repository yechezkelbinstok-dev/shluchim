S=/tmp/claude-0/s/744041121381/scratchpad; timeout 110 python3 $S/w/spk.py $S/ex_out4/$1.mp4 > $S/w/p/spk_$1.txt 2>&1; python3 - $S/w/p/spk_$1.txt <<'P'
import re,sys; t=open(sys.argv[1]).read(); print(sys.argv[1][-22:],'outside the date:',[(int(a),float(b),int(x),int(y)) for a,b,x,y in re.findall(r'\((\d+), ([\d.]+), \((\d+), (\d+)\)\)',t) if not(int(x)<=520 and int(y)<=170)], len(t))
P
