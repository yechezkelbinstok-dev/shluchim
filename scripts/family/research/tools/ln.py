import sys; sys.path.insert(0,'/tmp/claude-0/s/483723518809/scratchpad/tools'); from rel import load
k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=load(k); print(' '.join(L[a:b]))
