function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4])}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function signs(w){let a=w.slice().sort((x,y)=>x-y),n=a.length,m=n%2?a[(n-1)/2]:a[n/2-1]+a[n/2];return [Math.sign(sum(w)),Math.sign(m),Math.sign(sum(w.map(Math.sign)))]}
function parse(r,mode,schedule=null){
let w=[],states=[],events=[],lastlen=0,token=0,emissions=0,triggers=0;
for(let i=0;i<r.length;i++){if(mode==="delayed"&&i===0){states.push([0,0,0,0,0]);continue}
w.push(r[i]);let n=w.length,p=signs(w),trig=n>=3&&p[0]*p[mode==="unit"?2:1]<0;
let close=mode==="fixed"?n===4:mode==="delayed"?!!schedule[i-1]:n===8||trig;
if(close){token=3*(p[0]+1)+p[1]+1;lastlen=n;if(trig&&mode!=="fixed"&&mode!=="delayed")triggers++;events.push({i,len:n,trig});w=[];emissions++}
states.push([lastlen,token,w.length,emissions,triggers])}
return {states,events}
}
function all(w){let any=parse(w,"med"),unit=parse(w,"unit"),fixed=parse(w,"fixed"),schedule=Array(w.length).fill(0);for(let z of any.events)schedule[z.i]=1;let delayed=parse(w,"delayed",schedule);return [any,unit,fixed,delayed]}
let fixtures=0,checks=0,distinct=0,differentBoundary=0;
for(let [alphabet,length] of [[[-2,-1,0,1,2],6],[[-4,-2,-1,0,1,2,4],4]])for(let u=0;u<alphabet.length**length;u++){let w=[],k=u;for(let j=0;j<length;j++){w.push(alphabet[k%alphabet.length]);k=Math.floor(k/alphabet.length)}
let a=all(w),mirror=all(w.map(v=>-v)),scaled=all(w.map(v=>3*v));A(JSON.stringify(a[3].events.map(x=>[x.i,x.len]))===JSON.stringify(a[0].events.filter(x=>x.i+1<w.length).map(x=>[x.i+1,x.len])),"exact delayed lengths");
distinct+=+(signs(w)[1]!==signs(w)[2]);differentBoundary+=+(String(a[0].events.map(x=>x.i))!==String(a[1].events.map(x=>x.i)));
for(let t=0;t<length;t++){let pref=all(w.slice(0,t+1));for(let j=0;j<4;j++){A(String(a[j].states[t])===String(pref[j].states.at(-1)),"prefix");A(String(a[j].states[t])===String(scaled[j].states[t]),"scale");A(a[j].states[t][0]===mirror[j].states[t][0]&&(!a[j].states[t][0]||a[j].states[t][1]+mirror[j].states[t][1]===8),"reflection");checks++}}fixtures++}
A(distinct>0&&differentBoundary>0,"distinct grammar");
const rr=rows.slice(1).map((z,i)=>z.c-rows[i].c);
const [any,unit,fixed,delayed]=all(rr);
let A0=any.states,B0=unit.states,F0=fixed.states,D0=delayed.states;
A(JSON.stringify(delayed.events.map(x=>[x.i,x.len]))===JSON.stringify(any.events.filter(x=>x.i+1<rr.length).map(x=>[x.i+1,x.len])),"market exact durations");
function key(t){let x=+(rows[t].c>rows[t-1].c),a=A0[t-1],b=B0[t-1],c=F0[t-1],d=D0[t-1],lag=A0[t-2];A([a,b,c,d,lag].every(z=>z[0]>=3&&z[0]<=8),"warmup");
let joint=q=>54*x+9*(q[0]-3)+q[1];return [x,8*x+a[2],6*x+a[0]-3,9*x+a[1],joint(a),joint(b),joint(c),joint(d),joint(lag)]}
let cases=[];for(let t=19;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,e:[A0[t-1][3],B0[t-1][3],F0[t-1][3],D0[t-1][3]],trig:[A0[t-1][4],B0[t-1][4],D0[t-1][4]]})}
let names=["LAST","AGE","LENGTH","EMIT","MED","UNIT","FIX4","CLOCK-LAG","TOKEN-LAG"],sizes=[2,16,12,18,108,108,108,108,108];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});


let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsUNIT:cmp(5),vsFIX:cmp(6),vsCLOCKLAG:cmp(7),vsTOKENLAG:cmp(8)}});out.push({lo,hi,n:y.length,any_vs_unit:te.filter(x=>x.k[4]!==x.k[5]).length,any_vs_fixed:te.filter(x=>x.k[4]!==x.k[6]).length,any_vs_clock:te.filter(x=>x.k[4]!==x.k[7]).length,clock_vs_token:te.filter(x=>x.k[7]!==x.k[8]).length,emissions:te.at(-1).e.map((v,j)=>v-te[0].e[j]),triggers:te.at(-1).trig.map((v,j)=>v-te[0].trig[j]),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,checks,distinct,differentBoundary,exact_delay_pairs:delayed.events.length,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));

