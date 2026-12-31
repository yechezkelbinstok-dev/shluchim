import sys; sys.path.insert(0,'.')
from lchaim import *
W=[('Blumi','Rosenfeld'),('Sara','Rosenfeld'),('Frumie','Rosenfeld'),('Mendel','Weiss','Chavi'),('Bracha','Weiss'),('Devorah','Weiss'),('Moshe','Weiss','Rivky'),('Rena','Greenberg'),('Chavie','Greenberg'),('Benny','Greenberg'),('Yossi','Hazan'),('Mendi','Hazan'),('Mushky','Hazan'),('Batya','Hazan'),('Mendel','Hazan'),('Levi','Broner'),('Mushka','Broner'),('Chaya','Broner'),('Esty','Baumgarten'),("Chana'le",'Baumgarten'),('Zalmy','Chanowitz'),('Mintcha','Mayzlesh'),('Shea','Shmotkin'),('Mussie','Shmotkin'),('Chaya','Posner'),('Mottel','Zirkind'),('Chana Raizel','Banin'),('Menny','Greenberg'),('Zeesha','Grossbaum'),('Chaya','Unsdorfer')]
for e in E:
    for z in 'gk':
        for w in W:
            if e[z][0]==w[0] and e[z][1]==w[1]:
                fa=fg(e,z); F=fathers2(e,z) if fa else fathers(e,z)
                print(e['d'],e['g'],e['k'],e.get('gf'),e.get('kf'),'|',z,who(e,z),'|',[(nm(i),sorted(T1[i])) for i in F][:6])
