function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}









const rank=a=>a.map(x=>a.filter(y=>y<x).length),sgn=Math.sign;
function area(x,y){return sum(x.map((v,i)=>v*y[(i+1)%x.length]-x[(i+1)%x.length]*y[i]))}
function triangles(x,y){let v=0;for(let i=1;i<x.length-1;i++)v+=(x[i]-x[0])*(y[i+1]-y[0])-(x[i+1]-x[0])*(y[i]-y[0]);return v}
function assoc(x,y){let s=0;for(let i=0;i<x.length;i++)for(let j=i+1;j<x.length;j++)s+=sgn(x[j]-x[i])*sgn(y[j]-y[i]);return sgn(s)}
function emit(a,b){let x=rank(a),y=rank(b),v=area(x,y),s=assoc(x,y);return [s+1,sgn(v)+1,v===0?0:Math.abs(v)<8?1:2,v]}
function key(a,b,c,d,l){let [s,v,m]=emit(a,b),[,w]=emit(c,d),co=sum(a.slice(1).map((x,i)=>+(x>a[i])));return [l,5*l+co,3*l+s,3*l+v,3*l+m,9*l+3*s+v,3*l+w]}
const names=["LAST","COUNT-LAST","ASSOC","AREA","ABS-AREA","ASSOC-AREA","AREA-LAG"],sizes=[2,10,6,6,6,18,6];
function counts(xs,j){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of xs)a[x.y][x.k[j]]++;return a}
function probs(a,j,k){let s=sizes[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)}
function equal(a,b){return JSON.stringify(a)===JSON.stringify(b)}
let recomputes=0;
function replay(tr,te,j,mode){let a=counts(tr,j),hist=tr.slice(),start=0,out=[];for(let i=0;i<te.length;i++){if(i%50===0||i===te.length-1){A(equal(a,counts(hist.slice(start),j)),"count recompute");recomputes++}let x=te[i];out.push(probs(a,j,x.k[j]));if(mode!==0){a[x.y][x.k[j]]++;hist.push(x);if(mode===2){let z=hist[start++];a[z.y][z.k[j]]--;A(a[z.y][z.k[j]]>=0,"nonnegative")}}}return out}

let fixtures=0;for(let a=0;a<256;a++){let xs=Array.from({length:8},(_,i)=>{let r=rng(20261228+a*97+i),f=()=>Array.from({length:5},()=>Math.floor(r()*5)),p=f(),v=f(),q=f(),w=f();return {k:key(p,v,q,w,+(p[4]>p[3])),y:(a>>i)&1}}),tr=xs.slice(0,4),te=xs.slice(4),alt=te.map((x,i)=>({...x,y:i>=2?1-x.y:x.y}));for(let j=0;j<7;j++)for(let mode=0;mode<3;mode++){let p=replay(tr,te,j,mode),q=replay(tr,alt,j,mode);A(p.slice(0,3).every((v,i)=>v===q[i]),"future label leakage");fixtures++}}
const fixtureRecomputes=recomputes;recomputes=0;let parity=0;const prior={"2015":[0.4405878110349801,0.5125465801178026,0.503050246423849,0.44224065392475054,0.44224065392475054,0.4955974275754298,0.4447499699483111],"2016":[0.5306776556776557,0.532051282051282,0.4602564102564103,0.5392857142857144,0.5443223443223444,0.5555860805860806,0.5010989010989011],"2017":[0.46596711919292566,0.47599327438037115,0.4670569186698219,0.5327873956906215,0.485178727114211,0.48211172001494584,0.4509278864117574],"2018":[0.5563164534150298,0.48427644620652366,0.5203189763921428,0.5200036042530185,0.45389559680422903,0.5075088604553373,0.4679822190184417],"2019":[0.5100522899386946,0.5279781223704773,0.4715109989181392,0.5574137516528429,0.4804213246784469,0.4543815362423368,0.554138117562207],"2020":[0.573618844975629,0.5033840373036352,0.5246200974844191,0.5091787767667164,0.5304072917138244,0.49759684307423,0.49070049949446937]};
const cases=[];for(let t=5;t<rows.length-1;t++){let a=rows.slice(t-4,t+1),b=rows.slice(t-5,t);cases.push({k:key(a.map(x=>x.c),a.map(x=>x.v),b.map(x=>x.c),b.map(x=>x.v),+(rows[t].c>rows[t-1].c)),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
A(cases.every(c=>c.k.every((k,j)=>k>=0&&k<sizes[j])),"alphabet");
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),P=[],arm=[];for(let j=0;j<7;j++){let p=[0,1,2].map(mode=>replay(tr,te,j,mode));A(p[0][0]===p[1][0]&&p[0][0]===p[2][0],"initial equality");for(let mode=0;mode<3;mode++){P.push(p[mode]);arm.push({j,mode,name:names[j]+"-"+["FIXED","CUMUL","ROLL"][mode]})}}let y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=P.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=arm.map((a,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name:a.name,ba:ba(ok,ix),vsFixed:cmp(3*a.j),vsLASTsame:cmp(a.mode),vsLASTfixed:cmp(0),vsCOUNTsame:cmp(3+a.mode)}});for(let j=0;j<7;j++){A(Math.abs(results[3*j].ba-prior[lo][j])<1e-12,'fixed replay');parity++}out.push({lo,hi,n:y.length,train:tr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return {fixtures,fixtureRecomputes,recomputes,parity,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
