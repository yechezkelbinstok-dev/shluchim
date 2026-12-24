cd /tmp/claude-0/s/744041121381/scratchpad
for c in alter_rebbe mitteler_rebbe tzemach_tzedek rashab; do
 (python3 miss.py $c "T’CHUM HAMOSHAV" 30.2,53.0 30.1,51.2 29.0,52.4 28.6,53.0 29.6,51.8 2>&1 | grep -v -i font > sp_$c.txt) &
done; wait; echo done > sp_done
