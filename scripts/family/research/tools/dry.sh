S=/tmp/claude-0/s/934799549803/scratchpad; cd $S; : > all.txt; for f in "$@"; do python3 mk.py $f; cat ${f%.txt}l.txt >> all.txt; done
cd /home/user/shluchim/scripts/family; FAM=/home/user/shluchim/work/family PYTHONHASHSEED=0 python3 -s teshuros.py add $S/all.txt -n > $S/all.out; grep '^!!' $S/all.out; wc -l $S/all.out
