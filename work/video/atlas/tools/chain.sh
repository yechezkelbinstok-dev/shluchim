cd /tmp/claude-0/s/744041121381/scratchpad
(python3 chain.py alter_rebbe,mitteler_rebbe,tzemach_tzedek,maharash,rashab,frierdiker_rebbe 2>&1 | grep -v "planned\|onfig" > chain1.txt) &
(python3 chain.py rr1930,poland,france,chicago,paris 2>&1 | grep -v "planned\|onfig" > chain2.txt) &
wait; echo done > chain.done
