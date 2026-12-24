cd /tmp/claude-0/s/744041121381/scratchpad
i=0
for c in alter_rebbe mitteler_rebbe tzemach_tzedek rashab; do
 (python3 miss.py $c "RUSSIAN EMPIRE" 34.6,54.0 33.6,55.85 34.3,56.4 32.8,57.0 36.2,56.4 33.5,53.2 2>&1 | grep -v -i font > sp_$c.txt) &
done; wait; echo done > sp_done
