import sys,cv2; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
F=film.Film(sys.argv[1]); print('lost',F.lost)
for w in sys.argv[2].split(','):
    for i,r in F.P.items():
        if F.T[i][0]==w: print(w,r)
for f in map(int,sys.argv[4:]): cv2.imwrite(f'{sys.argv[3]}{f}.png',F.draw(f)); print(f,F.DS[f][1],flush=True)
