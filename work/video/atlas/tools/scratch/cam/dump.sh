# dump.sh PART KEY: costs of one name to /dev/shm/dumpway.npz (KEY as LITHUANIA|1919)
S=/tmp/claude-0/s/744041121381/scratchpad; cd /home/user/shetachim/work/video/atlas; rm -f $S/cmp/dump.end; DUMPWAY="$2" LOOKS=$S/cam/looks$1.pkl TRY=pass WAYS_TO=/dev/shm/x$1.npz python3 landways.py $1 > $S/cmp/dump.log 2>&1; touch $S/cmp/dump.end
