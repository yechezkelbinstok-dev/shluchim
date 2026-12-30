# How the usual times of the davening clock (davening/index.html, PARTS) were worked out, in December 2026.
# A minyan's times (named in the note above PARTS) are split between the parts by the words in each.
# It reads the text of the Chabad weekday siddur from Sefaria, which is not kept here. Save each as <name>.json, from
# https://www.sefaria.org/api/v3/texts/Weekday_Siddur_Chabad,_Shacharit,_<section> (Hebrew):
#   b1 Morning Blessings, b2 Morning Prayer, b3 Kaddish DeRabbanan, hodu Hodu, psd Pesukei Dezimra, shema Blessings of the Shema,
#   amidah The Amidah, c1 Tachnun, c2 Torah Reading, c3 Ashrei Uva LeZion, c4 Song of the Day, c5 Mourner's Kaddish, c6 Kaveh, c7 Aleinu
# Then run python3 times.py in that folder.
import json,re
def flat(x): return [x] if isinstance(x,str) else [z for y in x for z in flat(y)]
def clean(s):
    t=re.sub('<[^>]+>',' ',s).replace('\u05be',' ').replace('\u05c0',' ').replace('|',' '); return re.sub('[\u0591-\u05c7\u034f]','',t)
def words(s): return len(re.findall('[\u05d0-\u05ea][\u05d0-\u05ea"\u05f4\u05f3\']*',clean(s)))
T={n:[words(s) for s in flat(json.load(open(n+'.json'))['versions'][0]['text'])] for n in ['b1','b2','b3','hodu','psd','shema','amidah','c1','c2','c3','c4','c5','c6','c7']}
s=lambda n,*i: sum(T[n][k] for k in i); r=lambda a,b: range(a,b+1)
half,shalem,yasom,rab=58,97,85,126; K=142/60
k=lambda w:w/K
out=[]
def block(total,parts):  # parts: (id,name,words or ('fixed',sec),tags)
    fixed=sum(p[2][1] for p in parts if isinstance(p[2],tuple)); w=sum(p[2] for p in parts if not isinstance(p[2],tuple)); sp=(total-fixed)/w
    res=[(p[0],p[1],p[2][1] if isinstance(p[2],tuple) else p[2]*sp,p[3]) for p in parts]
    print('--',total,'words a minute',round(60/sp)); 
    rr=[max(5,int(x[2]//5*5)) for x in res]
    for i in sorted(range(len(res)),key=lambda i:rr[i]-res[i][2]):
        if sum(rr)<total: rr[i]+=5
    print(sum(rr)); out.extend((a,b,c,d) for (a,b,_,d),c in zip(res,rr)); return 60/sp
pace=200/60
br=s('b1',1,3,4,*[i for i in r(6,21) if i!=14],22,23,25,26,27,28,29,30,31); ry=s('b2',40,41); print('brachos',br,'korbanos',s('b2',*[i for i in r(1,39) if i not in (6,17)]),'ry',ry)
f=lambda x:('f',x)
block(300,[('brachos','ברכות השחר',f(br/pace),''),('korbanos','קרבנות',1,''),('yishmael','רבי ישמעאל',f(ry/pace),''),('kaddish1','קדיש דרבנן',f(k(rab)),'minyan')])
block(660,[('hodu','הודו',s('hodu',0,1,2,3),''),('mizmorshir','מזמור שיר',s('hodu',4,5,6,7),''),('boruch','ברוך שאמר',s('psd',1),''),('sodah','מזמור לתודה',s('psd',2),''),('yehi','יהי כבוד',s('psd',3),''),('ashrei','אשרי',s('psd',4),''),
 *[('hal%d'%(i+1),"הללוי-ה %s'"%x,T['psd'][5+i],'') for i,x in enumerate('אבגדה')],('leolam',"ברוך ה'",T['psd'][10],''),('vayevarech','ויברך דוד',s('psd',11,12,13),''),('yashir','אז ישיר',T['psd'][14],''),('yishtabach','ישתבח',T['psd'][15],''),('kaddish2','חצי קדיש',f(k(half)),'minyan')])
block(150,[('borchu','ברכו',f(10),'minyan'),('yotzer','יוצר אור',s('shema',*r(0,7)),''),('ahavas','אהבת עולם',T['shema'][8],'')])
out+= [('shema','שמע',210,''),('emes','אמת ויציב',90,''),('tehilos','תהלות לא-ל',30,''),('shmone','שמונה עשרה',420,''),('chazara','חזרת הש"ץ',360,'minyan')]
songs=[T['c4'][i] for i in (7,11,15,19,23,27)]
p=block(780,[('tachanun','תחנון',s('c1',*r(1,8)),'tachanun'),('shomer','שומר ישראל',s('c1',27,28,29,30,32,33),'tachanun'),('kaddish3','חצי קדיש',f(k(half)),'minyan'),
 ('ashrei2','אשרי',T['c3'][0],''),('lamnatzeach','למנצח',T['c3'][2],'tachanun'),('uva','ובא לציון',T['c3'][3],''),('kaddish4','קדיש שלם',f(k(shalem)),'minyan'),
 ('tefilah','תפלה לדוד',T['c4'][1],'tachanun'),('beis','בית יעקב',s('c4',2,3,4),''),('shir','שיר של יום',sum(songs)/6+15+49,''),('kaddish5','קדיש יתום',f(k(yasom)),'minyan'),
 ('ein','אין כאלקינו',s('c6',0,1,2,3,4),''),('kaddish6','קדיש דרבנן',f(k(rab)),'minyan'),('aleinu','עלינו',s('c7',0,1),''),('kaddish7','קדיש יתום',f(k(yasom)),'minyan'),('altira','אל תירא',T['c7'][6],'')])
v=s('c1',*r(10,26)); print('vehu rachum',v,'words',round(v/p*60),'sec')
print('total',sum(o[2] for o in out),'yachid',sum(o[2] for o in out if 'minyan' not in o[3]))
for o in out: print(o)
