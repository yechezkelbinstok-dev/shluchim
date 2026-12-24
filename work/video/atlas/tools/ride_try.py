import sys,time; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); import rail
D='/tmp/claude-0/s/744041121381/scratchpad/rail'; t=time.time()
S={'Riga':(24.12,56.946),'Meitene':(23.99,56.38),'Siauliai':(23.32,55.92),'Tilsit':(21.89,55.075),'Kbg':(20.495,54.695),'Dirschau':(18.80,54.095),'Schn':(16.75,53.147),'Berlin':(13.435,52.51),'Prague':(14.435,50.083),'Vienna':(16.34,48.185),'Udine':(13.242,46.056),'Trieste':(13.755,45.64)}
g=sys.argv[1]
if g=='a': R=rail.Rail(D,'1929-07-30',(12,51,27,58.5)); Q=[['Riga','Meitene','Siauliai','Tilsit','Kbg','Dirschau','Schn','Berlin']]
if g=='b': R=rail.Rail(D,'1929-08-01',(11,45,20,53)); Q=[['Berlin','Prague'],['Prague','Vienna'],['Vienna','Udine','Trieste']]
print(len(R.P),round(time.time()-t,1))
for q in Q:
    for a,b in zip(q,q[1:]):
        L,i=R.ride([S[a],S[b]]); print(a,b,i,round(time.time()-t,1))
