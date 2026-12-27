# one3.py NAME F "x,y;..." LO HI: what a land place (at picture place x,y at frame F) costs a name of Part 3 at each look
import sys, numpy as np
z=np.load('/dev/shm/d3_'+sys.argv[1].replace(' ','_')+'.npz'); fr=z['fr']; A=z['A']; C=z['C']; F=int(sys.argv[2]); lo,hi=int(sys.argv[4]),int(sys.argv[5]); k=int(np.argmin(abs(fr-F)))
for q in sys.argv[3].split(';'):
    x,y=map(float,q.split(',')); g=(x-960)/A[k,0]+A[k,2],(y-540)/A[k,0]+A[k,3]; o=[]
    for j in range(len(fr)):
        if not lo<=fr[j]<=hi: continue
        X=(g[0]-A[j,2])*A[j,0]+960; Y=(g[1]-A[j,3])*A[j,0]+540; w,h=z['wh'][j]; i,l=int(X//16),int(Y//16)
        vis=-w/2<X<1920+w/2 and -h/2<Y<1080+h/2; c=float(C[j,l,i]) if 0<=i<C.shape[2] and 0<=l<C.shape[1] else -1
        o.append(f"{fr[j]}:{X:.0f},{Y:.0f}{'' if z['has'][j] else 'x'}{'' if vis else 'o'} c{c:.0f} F{z['F'][j,0]:.0f} a{z['away'][j]:.0f}")
    print(q,'|',' '.join(o))
