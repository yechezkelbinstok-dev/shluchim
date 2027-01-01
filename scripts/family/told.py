# one name, told two ways: Yudi for Yehuda, Mayer for מאיר
import re
GR={}
for g in re.search(r'const CALLED = `(.*?)`',open(W0+'web/family.html').read() if (W0:='/home/user/shluchim/') else '',re.S)[1].split(';'):
    w=g.split(); [GR.setdefault(z,w[0]) for z in w]
GR.update({z:'freida' for z in 'freida freidy fraida fraidy fraidi freidi frida frieda freyda fradi'.split()})
for z in 'nechemia nochum yechiel yoel yechezkel chana chaya chava hinda shmaryahu shimon'.split(): GR[z]=z
GR.update(nachum='nochum',mayer='meir',meyer='meir',meir='meir',schneor='shneur',shneor='shneur',schneur='shneur',shneur='shneur',shaul='shaul',shauli='shaul')
bones=lambda w:re.sub(r'(?!^)[aeiouyhw]','',re.sub(r'(.)\1+',r'\1',re.sub('tz|ts','z',w).replace('sch','s').replace('sh','s').replace('ch','h').replace('kh','h').replace('ph','f').replace('ck','k')))
def key(w): w=re.sub(r"[^a-z]",'',w.lower()); return GR.get(w) or (bones(w) if len(w)>1 else '')
# (what neither has: the posts' and the map's short names)
NK={}
for g in """shmuel shmuli shmully shmulie shmueli mulik|yisroel sroli srolik yisrolik isroel israel isroeil yisroeil|dovber dovi beryl berry bery sholomber duber|yehoshua hoshi heshy yehoshuah shuey shui shuie shua|chava chavi chavie chavy|chana chani chanie chany channie chanah channa|rivka rivki rivkie rivky rivkah
shlomo shlomie shlomi shlomy|avrohom avremi avremil avrumi avraham|yosef yossie yosi yossi yossel|yaakov yanki yaak kobi yankel yanky|mordechai moti motty motti mordy mottel|leib leibi leibele leiby leibel|devorah dvorah devoiry dvora devory|sarah sorah suri sori soroh sara sury
miriam miri mirel mirele|rochel racheli rochie rachel|menachem nachi|elimelech meilech|yehudis judith yudis|tzvi hersh tzviki hershel hirsh hirsch|yitzchok itchy itchel yitzy yitzi itzik|chaim chaimke|esther esti etty esty|shterna sterni shterni sterna|nechama chamy|yekusiel kusi kushi|shneur shnuer
zushe zushy zusha|dovid dovy duddy dudi|eliyahu elya ely eli|binyomin benny|bentzion benzi benzion bentzy|aharon arele|moshe moshi moishe|yechiel chilik|gittel gitty|shaina shaindy|mina minky|mendel mendy mendi menahem|mushka mush mussie mussi mushky mushkie mushki moussia musya musia moussie muskah mussia mushkah mashuka|chaya chayale chayala haya|zalman zalmy zalmen|asher osher oshi|elazar elozor elozer|leib laibel laibl|yosef yoisef|moshe moshy|yechezkel chezky chesky|yeshaya yishaya shaya shaye|zusha zushi""".replace('\n','|').split('|'):
    a,*b=g.split()
    for w in b: NK[w]=a
def nick(w): w=re.sub(r"[^a-z]",'',w.lower()); return key(NK.get(w,w))
