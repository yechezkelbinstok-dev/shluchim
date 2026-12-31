const fs=require('fs'),W='/home/user/shluchim/web/';const src=fs.readFileSync(W+'index.html','utf8');
const a=src.indexOf('const NAME_FORMS'),b=src.indexOf('// (owner, Dec 22, on Rabbi Chaim Tzvi Groner');
const isHead=eval('(()=>{'+src.slice(a,b)+';return isHead})()');
const G=JSON.parse(fs.readFileSync(W+'data/centers.geojson'));const C={};for(const f of G.features)for(const c of f.properties.centers||[])C[c.id]=c;
const S=JSON.parse(fs.readFileSync(W+'data/shetachim.json'));const list=S.shetachim||S;
let subs=[];for(const f of ['sub-shetachim.json','subshetachim.json','subs.json'])if(fs.existsSync(W+'data/'+f)){const j=JSON.parse(fs.readFileSync(W+'data/'+f));subs=j.subs||j.subShetachim||j;}
const split=h=>String(h||'').replace(/^(Disputed)\s*[—–-]?\s*/,'').split(/[;,]|\s(?:and|&)\s/).map(x=>x.trim()).filter(Boolean);
let ok=0;const bad=[];
const chk=(k,s,h,caps)=>{for(const n of split(h)){const ps=caps.flatMap(i=>(C[i]&&C[i].personnel||[]));if(ps.some(p=>/Rabbi|Mr|Dr|^$/.test(p.title||'')&&isHead(p,n)))ok++;else bad.push([k,s.name,n,caps.map(i=>i+' '+(C[i]?C[i].name:'?')),ps.map(p=>p.firstName+' '+p.lastName+(p.isDeceased?' †':'')).slice(0,14)]);}};
for(const s of list)chk('S',s,s.headShliach,(s.capitals||(s.capital?[s.capital]:[])).map(x=>String(x.centerId)));
for(const s of subs)chk('sub',s,s.head,[String(s.capital)]);
console.log('linked',ok,'not',bad.length);for(const x of bad)console.log(JSON.stringify(x));
