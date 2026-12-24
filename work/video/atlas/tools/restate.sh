cd /tmp/claude-0/s/744041121381/scratchpad
python3 - <<'P'
import json,os,shutil
for A in('east','west'):
    D=f'atlas/{A}/states/'; os.makedirs(f'atlas/{A}/states_old',exist_ok=True); n=0
    for a,b,k in json.load(open(D+'states.json')):
        if (A=='east' and a<'1772-09-21') or ('1920-08-01'<b and a<'1939-10-06'):
            if os.path.exists(D+k+'.pkl'): shutil.move(D+k+'.pkl',f'atlas/{A}/states_old/{k}.pkl'); n+=1
    print(A,n)
P
JOBS=4 python3 /home/user/shetachim/work/video/atlas/prep_states.py east 1745-01-01 1947-07-01 | grep -v "done before"
JOBS=4 python3 /home/user/shetachim/work/video/atlas/prep_states.py west 1929-07-01 1947-07-01 | grep -v "done before"
echo ALLDONE
