function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4])}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function parse(r,mode,schedule=null){
let len=0,netg=0,netb=0,ag=0,ab=0,states=[],events=[],lastlen=0,token=0,emissions=0,triggers=0;
for(let i=0;i<r.length;i++){if(mode==="delayed"&&i===0){states.push([0,0,0,0,0]);continue}
let [g,b]=r[i];len++;netg+=g;netb+=b;ag+=mode==="sign"?Math.sign(g):mode==="laggap"?(i?r[i-1][0]:0):g;ab+=mode==="sign"?Math.sign(b):b;
let trig=len>=2&&Math.sign(ag)*Math.sign(ab)<0;
let close=mode==="fixed"?len===4:mode==="delayed"?!!schedule[i-1]:len===8||trig;
if(close){token=3*(Math.sign(netg+netb)+1)+Math.sign(netg-netb)+1;lastlen=len;if(trig&&mode!=="fixed")triggers++;events.push({i,len,trig});len=0;netg=netb=ag=ab=0;emissions++}
states.push([lastlen,token,len,emissions,triggers])}
return {states,events}
}
function all(w){let any=parse(w,"dynamic"),max=parse(w,"sign"),anti=parse(w,"laggap"),fixed=parse(w,"fixed"),schedule=Array(w.length).fill(0);for(let z of any.events)schedule[z.i]=1;let delayed=parse(w,"delayed",schedule);return [any,max,anti,fixed,delayed]}
let fixtures=0,checks=0;
for(let u=0;u<9**5;u++){let w=[],k=u;for(let j=0;j<5;j++){let v=k%9;w.push([v%3-1,Math.floor(v/3)-1]);k=Math.floor(k/9)}
let a=all(w),b=all(w.map(z=>z.map(v=>-v)));A(JSON.stringify(a[4].events.map(x=>[x.i,x.len]))===JSON.stringify(a[0].events.filter(x=>x.i+1<w.length).map(x=>[x.i+1,x.len])),"exact delayed lengths");
for(let j=0;j<5;j++){for(let t=0;t<5;t++){A(String(a[j].states[t])===String(all(w.slice(0,t+1))[j].states.at(-1)),"prefix");let v=a[j].states[t],z=b[j].states[t];A(v[0]===z[0]&&v[2]===z[2]&&v[3]===z[3]&&v[4]===z[4]&&(!v[0]||v[1]+z[1]===8),"reflection");checks++}fixtures++}}
const rr=rows.slice(1).map((z,i)=>{let g=z.o-rows[i].c,b=z.c-z.o;A(g+b===z.c-rows[i].c,"telescoping");return [g,b]});
const [any,max,anti,fixed,delayed]=all(rr);
let A0=any.states,M0=max.states,B0=anti.states,F0=fixed.states,D0=delayed.states;
A(JSON.stringify(delayed.events.map(x=>[x.i,x.len]))===JSON.stringify(any.events.filter(x=>x.i+1<rr.length).map(x=>[x.i+1,x.len])),"market exact durations");
function key(t){let x=+(rows[t].c>rows[t-1].c),a=A0[t-1],b=M0[t-1],anti=B0[t-1],c=F0[t-1],d=D0[t-1],lag=A0[t-2];A([a,b,anti,c,d,lag].every(z=>z[0]>=2&&z[0]<=8),"warmup");
let joint=q=>63*x+9*(q[0]-2)+q[1];
return [x,8*x+a[2],7*x+a[0]-2,9*x+a[1],joint(a),joint(b),joint(anti),joint(c),joint(d),joint(lag)]}
let cases=[];for(let t=19;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,e:[A0[t-1][3],M0[t-1][3],B0[t-1][3],F0[t-1][3],D0[t-1][3]],trig:[A0[t-1][4],M0[t-1][4],B0[t-1][4],D0[t-1][4]]})}
let names=["LAST","AGE","LENGTH","EMIT","DYNAMIC","SIGN-ONLY","LAG-GAP","FIX4","CLOCK-LAG","TOKEN-LAG"],sizes=[2,16,14,18,126,126,126,126,126,126];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});


let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsMIRROR:cmp(5),vsANTI:cmp(6),vsFIX:cmp(7),vsCLOCKLAG:cmp(8),vsTOKENLAG:cmp(9)}});out.push({lo,hi,n:y.length,any_vs_max:te.filter(x=>x.k[4]!==x.k[5]).length,any_vs_anti:te.filter(x=>x.k[4]!==x.k[6]).length,any_vs_clock:te.filter(x=>x.k[4]!==x.k[8]).length,clock_vs_token:te.filter(x=>x.k[8]!==x.k[9]).length,emissions:te.at(-1).e.map((v,j)=>v-te[0].e[j]),triggers:te.at(-1).trig.map((v,j)=>v-te[0].trig[j]),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,checks,exact_delay_pairs:delayed.events.length,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
