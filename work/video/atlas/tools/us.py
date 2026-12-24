import sys; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import film
film.at.Atlas=lambda a:None; film.FRONTS={}
for c in sys.argv[1].split(','):
    F=film.Film(c); print(c,{F.N[i][2]:[(a,b) for a,b,*_ in r] for i,r in F.PC.items() if F.N[i][2] in sys.argv[2].split(',')})
