# the whole run from own.py on (~55 s), then the profiles
cd /home/user/shluchim/scripts/family; export PYTHONHASHSEED=0 FAM=/home/user/shluchim/work/family; set -e
sed -n '/^python3 -s fixtree/,$p' run.sh > $FAM/tail.sh; sh -e $FAM/tail.sh
