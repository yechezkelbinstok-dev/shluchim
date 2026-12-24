# Part 3: the world clip from Yud Shevat (frame 1102) to its end, three workers, parts in renders/p3/parts
S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/jw/design; export NODE_PATH=$(npm root -g)
s=$(date +%s); echo "start $(date +%H:%M)"
CLIP=world FA=1102 FB=20809 PD=$S/renders/p3/parts node $S/render_range.cjs $S/renders/p3/world_part3_raw.mp4 3
echo "exit $? $(( $(date +%s) - s )) s $(date +%H:%M)"
