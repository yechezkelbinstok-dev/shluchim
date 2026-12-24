cd /tmp/claude-0/s/744041121381/scratchpad; mkdir -p chk; rm -f chk/*
printf '%s\n' alter_rebbe rr1930 rashab frierdiker_rebbe poland france mitteler_rebbe tzemach_tzedek maharash chicago paris | xargs -P 4 -I{} sh -c 'python3 names_chk.py {} 0 99999 2>&1 | grep -v -i font > chk/{}.txt'
echo done > chk/done
