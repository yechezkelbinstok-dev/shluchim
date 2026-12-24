import sys; sys.path.insert(0,sys.argv[2] if len(sys.argv)>2 else '/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.FRONTS={}
for c in sys.argv[1].split(','):
    F=film.Film(c); print('##',c,'lost',F.lost)
    for i,r in F.PC.items(): print('  ',F.N[i][2].replace('\n',' '),F.N[i][0][:4],[(q[0],q[1],'s' if q[4] else '','g' if q[5] else '') for q in r])
