# fix5.py: listed shluchim joined to the people of their name on the tree (w/l2.log read by hand) -> w/t/fix5.txt
import re
S='/tmp/claude-0/s/483723518809/scratchpad/'
NO={5906,17422,7221,287,1195,26048,32121,1551,26666,14627,4632,23256,5848,8307,17823,6613,24460,12860,14763,18640,10849,16029,11655,2103,13152,8860}
OK={}   # (cid|name, #N) of the "??" lines
YES='''119605|Mayer_Stambler 1397
119605|Meir_Stambler 1397
4406734|Dovid_Caytak 31332
118035|Menachem_Mendel_Cohen 5013
7025214|Mendel_Denburg 31907
4537390|Shmuel_Deutsch 20625
117782|Zalman_Edelman 32183
312357|Yoel_Eidelman 31535
118766|Shneor_Zalman_Goldberg 22030
118064|Mordechai_Gruzman 22175
246082|Levi_Moscowitz 31995
extra-austria-vienna-seminary|Zalman_Raskin 22546
119134|Shneor_Zalman_Raskin 22546
118275|Chaim_Rosenfeld 24599
118576|Mendel_Shmotkin 31928
5678758|Mendel_Shmotkin 31928
118060|Shlomo_Amitai 12836
117888|Aharon_Eliezer_Baruch 25924
117769|Menachem_Mendel_Begun 5835
117959|Shlomo_Chaimson 10340
117770|Shalom_Bar_Cochva 16692
503725|Mendel_Druk 1438
3354078|Eliahu_Eilfort 31467
3794545|Shmuel_Fogelman 18099
577207|Shmuel_Gancz 11481
120059|Yoseph_Y._Geisinsky 11777
5696796|Schneur_Ginsberg 25352
117773|Dovid_Goldberg 16295
6656482|Moshe_Gourarie 1619
6607537|Levi_Greenberg 15983
118454|Chaim_Greisman 12922
117695|Chaim_Grossbaum 18097
119759|Yosaif_Grossbaum 26310
2407885|Berel_Grunblatt 5887
extra-fr-le-cannet|Levi_Gurevitch 17383
741144|Shmuly_Gutnick 12656
118240|Dovid_Haller 18793
579914|Menachem_Hecht 15928
117873|Yosef_Y._Hecht 26453
249549|Meir_Holtzberg 10055
117831|Chil_Kalmenson 3027
702469|Zalman_A._Kantor 12865
extra-argentina-vicente-lopez|Menachem_Mendel_Kapelushnik 21097
118329|Leibel_Kaplan 7036
117651|M._Mendel_Katzman 7558
2456591|Yisroel_Menachem_Mendel_Kesselman 31382
117588|Sholom_Kessler 31478
117872|Chaim_Klein 11757
602561|Shlame_Landa 23802
4163520|Menachem_Mendel_Lazar 18463
249758|Mendel_Lichtenstein 1545
213095|Dov_Lisker 26249
4055177|Elimelech_Marelus 14548
1574050|Menahem_Mendel_Matusof 15921
1573394|Menahem_Mendel_Matusof 15921
411596|Alexander_Zusman_Neymark 9544
117892|Yaakov_Perman 11236
2043131|Berel_Pewzner 25054
118229|Shimon_H._Posner 6761
117636|Sholom_Raichik 26165
4642987|Aba_Raichik 23400
117773|Eliyahu_Rosenfeld 16957
119448|Yechiel_Schanowitz 16159
5696796|Shneur_Schapiro 31763
118103|Menachem_Shaikevitz 7866
117814|Hershel_Spalter 8417
118012|Daniel_Treiger 24101
117871|Noam_Wagner 2350
120175|Berel_Weitman 17309
117773|Toive_Weitman 17311
7392590|Aryeh_Wells 14222
5181695|Sholom_Wilansky 31635
2025946|Shlomo_Zarchi 6552
117848|Avrohom_Baruch_Pevzner 12094
117848|Avrohom_Borouh_Pevzner 12094
5268388|Menachem_Kats 21554
2581864|Yaakov_Y._Raskin 3355'''.split('\n')
yes={tuple(l.rsplit(' ',1)) for l in YES}; used=set(); out=[]; seen=set()
for l in open(S+'w/l2.log',encoding='utf8'):
    m=re.match(r'(OK|\?\?) \S+ \S+ \S+ \| @(\S+) \+ .*?\|tree (?:#(\d+)|-) \|\| #(\d+)',l)
    if not m: 
        if l[:2] in('OK','??'): print('??',l[:120])
        continue
    k,w,t,n=m.groups()
    if int(n)>=32167: used.add((w,n)); continue   # (a new one, tied to his listing already)
    if k=='OK' and int(n) in NO and (w,n) not in yes: continue
    if k=='??' and (w,n) not in yes: continue
    used.add((w,n))
    if (w,n) in seen: continue
    seen.add((w,n))
    j='#'+t if t else '@'+w if w.split('|')[0].isdigit() else '[m:'+w.replace('_',' ')+']'
    out.append(f'#{n} isx {j}')
for y in sorted(yes-used): print('not found:',y)
add=S+'w/t/fix5.add'
import os
a=open(add,encoding='utf8').read().rstrip('\n').split('\n') if os.path.exists(add) else []
open(S+'w/t/fix5.txt','w',encoding='utf8').write('\n'.join(['== listed | shluchim listed on the map who stood apart from their own families on the tree |']+out+a)+'\n')
print(len(out),'lines',len(a),'by hand')
