function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}



function content(w){let p=0,a=0;for(let v of w){p+=v;a+=p}let q=w.slice().sort((x,y)=>x-y),n=q.length,md=n%2?q[(n-1)/2]:q[n/2-1]+q[n/2];return [Math.sign(p),Math.sign(md),Math.sign(2*a-(n+1)*p)]}
function robust(w){if(!w.length)return false;let N=sum(w);return N>0?N>Math.max(...w):N<0?N<Math.min(...w):false}
function brute(w){let N=sum(w),sg=Math.sign(N);return !!sg&&w.every(x=>Math.sign(N-x)===sg)}
function parse(r,policy,schedule=null){
let w=[],states=[],events=[],lastlen=0,token=0,emissions=0,triggers=0;
for(let i=0;i<r.length;i++){if(policy==="delay"&&i===0){states.push([0,0,0,0,0,0]);continue}
let v=policy==="unit"?w.map(Math.sign):w,prev=robust(v),sp=Math.sign(sum(v));w.push(r[i]);let z=policy==="unit"?w.map(Math.sign):w,n=w.length,now=robust(z),sc=Math.sign(sum(z)),same=sp!==0&&sp===sc;
let trig=n>=3&&(policy==="reverse"?prev&&!now&&same:policy==="level"?now:!prev&&now&&same);
let close=policy==="fixed"?n===4:policy==="delay"?!!schedule[i-1]:n===8||trig;
if(close){let p=content(w);token=9*(p[0]+1)+3*(p[1]+1)+p[2]+1;lastlen=n;if(trig&&!["fixed","delay"].includes(policy))triggers++;events.push({i,len:n,trig});emissions++;w=[]}
states.push([lastlen,token,w.length,emissions,triggers,w.length?(robust(w)?2:1):0])}return {states,events}}
function all(w){let a=parse(w,"transition"),s=Array(w.length).fill(0);for(let z of a.events)s[z.i]=1;return [a,parse(w,"reverse"),parse(w,"unit"),parse(w,"level"),parse(w,"fixed"),parse(w,"delay",s)]}
let fixtures=0,checks=0,distinct=0,levelDiff=0;
A(robust([3,3])&&!robust([3,-1])&&robust([3,-1,3]),"example");
for(let u=0;u<5**6;u++){let w=[],k=u;for(let j=0;j<6;j++){w.push(k%5-2);k=Math.floor(k/5)}
let a=all(w),scaled=all(w.map(v=>3*v));A(JSON.stringify(a[5].events.map(x=>[x.i,x.len]))===JSON.stringify(a[0].events.filter(x=>x.i+1<w.length).map(x=>[x.i+1,x.len])),"exact delayed lengths");
distinct+=+(String(a[0].states)!==String(a[2].states));levelDiff+=+(String(a[0].states)!==String(a[3].states));
for(let t=0;t<6;t++){let p=w.slice(0,t+1),pref=all(p);A(robust(p)===brute(p),"extrema");for(let j=0;j<6;j++){A(String(a[j].states[t])===String(pref[j].states.at(-1)),"prefix");A(String(a[j].states[t])===String(scaled[j].states[t]),"scale");checks++}}fixtures++}A(distinct>0&&levelDiff>0,"distinct grammar");
const rr=rows.slice(1).map((z,i)=>z.c-rows[i].c),a=all(rr),R=a[0].states;
A(JSON.stringify(a[5].events.map(x=>[x.i,x.len]))===JSON.stringify(a[0].events.filter(x=>x.i+1<rr.length).map(x=>[x.i+1,x.len])),"market exact durations");
let cases=[];for(let t=19;t<rows.length-1;t++){let x=+(rr[t-1]>0),states=a.map(z=>z.states[t-1]),lag=R[t-2];A([...states,lag].every(z=>z[0]>=3&&z[0]<=8),"warmup");let joint=q=>162*x+27*(q[0]-3)+q[1];cases.push({k:[x,6*x+states[0][0]-3,3*x+states[0][5],...states.map(joint),joint(lag)],y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,e:states.map(q=>q[3]),trig:states.map(q=>q[4]),robust:states[0][5]})}
let names=["LAST","LENGTH","OPEN","TRANSITION","REVERSE","UNIT","LEVEL","FIX4","CLOCK-LAG","TOKEN-LAG"],sizes=[2,12,6,324,324,324,324,324,324,324];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});


let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsUNIT:cmp(5),vsREVERSE:cmp(4),vsLEVEL:cmp(6),vsFIX:cmp(7),vsCLOCKLAG:cmp(8),vsTOKENLAG:cmp(9)}});out.push({lo,hi,n:y.length,route_vs:[4,5,6,7,8,9].map(j=>te.filter(x=>x.k[3]!==x.k[j]).length),open_counts:[0,1,2].map(j=>te.filter(x=>x.robust===j).length),emissions:te.at(-1).e.map((v,j)=>v-te[0].e[j]),triggers:te.at(-1).trig.map((v,j)=>v-te[0].trig[j]),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,checks,distinct,levelDiff,exact_delay_pairs:a[5].events.length,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));