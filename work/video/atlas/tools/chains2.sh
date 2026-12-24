# both name chains at once, on the final planner: Part 1's from alter_rebbe, Part 2's from rr1930 (from frierdiker_rebbe's
# last picture as it is now)
S=/tmp/claude-0/s/744041121381/scratchpad; J=/home/user/shetachim/work/video/design/journey
( bash $J/chain.sh rr1930 poland france chicago paris; echo "CHAIN_P2_DONE $(date +%H:%M)" ) > $S/chain_p2.log 2>&1 &
( bash $J/chain.sh alter_rebbe mitteler_rebbe tzemach_tzedek maharash rashab frierdiker_rebbe; echo "CHAIN_P1_DONE $(date +%H:%M)" ) > $S/chain_p1.log 2>&1 &
wait; echo "BOTH_DONE $(date +%H:%M)"
