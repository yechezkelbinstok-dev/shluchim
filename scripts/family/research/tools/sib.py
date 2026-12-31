# fathers known from the l'chaim posts: one name, one family name, one town, and standing twice
from towns import *
import itertools
CAL={}
for g in "avremel avremi avrumi avrohom avraham abraham;berel berl ber dovber dov sholomber;yossi yossel yosel yosef yaisef joseph yoseph yossef yoisef;mendy mendi mendel menachem;shimon shimi;itche itchke yitzi itzik yitzchok yitzchak yitzhak;zalmen zalmy zalmi zalman shneur schneur shnuer;shmulik shmuly shmuel shmuli;moishe moishy moshe moise;leibel leibl leib yehuda yudi;hershel hershl hirsh tzvi zvi hirshel;srulik sruli yisroel yisrael israel;yanky yankel yaakov yakov yaacov;motti motty mordy mottel mordechai mordchai;shloime shloimy shlomo shloimie;laizer lazer leizer eliezer elazar;dovi dovid david duvid dudi;velvel wolf zev zeev;shua yehoshua;shaya yeshaya;pinny pinchas pinchos;benny binyomin benjamin binyamin bentzi bentzion;zushe zusha zushi zussy;nosson noson nussi;chanoch hendel;eli eliyahu;aron aharon aaron ari arye aryeh;levi levik;meir mayer;chaim;refoel rafi raphael;nochum nachum nochem;asher;gershon;michoel michael;ephraim efraim;hillel;peretz;boruch baruch;uriel uri;shaul;menashe".split(';'):
    w=g.split()
    for q in w: CAL[nz(q)]=w[0]
gk=lambda s:{CAL.get(nz(q),nz(q)) for q in re.split(r'[^A-Za-z]+',s) if len(q)>1}
fa=[i for i in range(len(P)) if K[i] and not P[i].get('x') and P[i]['n'][0]]
RW={i:rows(i) for i in fa}
B=defaultdict(list)
for i in fa:
    if RW[i]:
        e=P[i]['n'][0].split(); B[nz(e[-1])].append(i)
pr=[]
for s,l in B.items():
    for i,j in itertools.combinations(l,2):
        if not (gk(' '.join(P[i]['n'][0].split()[:-1]))&gk(' '.join(P[j]['n'][0].split()[:-1]))): continue
        ti={CT(r[1]) for r in RW[i] if gk(r[2])&gk(P[i]['n'][0])}; tj={CT(r[1]) for r in RW[j] if gk(r[2])&gk(P[j]['n'][0])}
        ts=(ti|pl2(i))&(tj|pl2(j))-{''}
        if not ts or close(i,j): continue
        if par(i) and par(j): continue
        pr.append((len(l),i,j,ts))
print(len(pr))
for c,i,j,ts in sorted(pr,key=lambda x:x[0]):
    f=lambda i:f"{i} {n(i)} ={','.join(n(q) for q in P[i].get('s') or [])} <{'&'.join(n(q) for q in par(i))} >{', '.join(n(k) for k in K[i][:9])} {[r[0]+'['+r[2]+'] '+r[3]+' '+r[1][:16] for r in RW[i]][:4]}"[:330]
    print(f"{c} {ts}\n   {f(i)}\n   {f(j)}")
