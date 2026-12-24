cd /tmp/claude-0/s/744041121381/scratchpad
for A in east west; do rm -rf atlas/$A/states_prev; cp -r atlas/$A/states atlas/$A/states_prev; rm -f atlas/$A/states/*.pkl; done
JOBS=4 python3 /home/user/shetachim/work/video/atlas/prep_states.py east 1745-01-01 1947-07-01 | cut -c1-300
JOBS=4 python3 /home/user/shetachim/work/video/atlas/prep_states.py west 1929-07-01 1947-07-01 | cut -c1-300
echo ALLDONE
