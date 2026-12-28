function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4])}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}




function pop(m){return (m&1)+((m>>1)&1)+((m>>2)&1)}
function mark(a,b){let y=+(b.c>a.c);return 4* +(y!== +(2*b.c>a.h+a.l))+2* +(y!== +(b.h+b.l>2*a.c))+ +(y!== +(b.h+b.l>a.h+a.l))}
function parse(rr,mm,mode,schedule=null){
let n=0,p=0,mask=0,bits=0,unstable=0,len=0,tok=0,events=[],states=[],triggers=0;
for(let i=0;i<rr.length;i++){if(mode==="delayed"&&i===0){states.push([0,0,0,0,0]);continue}
n++;p+=rr[i];let m=mm[i];mask|=m;bits+=pop(m);unstable+= +(m!==0);let trig=n>=2&&(mode==="count"?bits>=3:mask===7),close=mode==="fixed"?n===4:mode==="delayed"?!!schedule[i-1]:n===8||trig;
if(close){len=n;tok=2*(Math.sign(p)+1)+ +(2*unstable>n);if(trig&&mode!=="fixed"&&mode!=="delayed")triggers++;events.push({i,len,trig});n=p=mask=bits=unstable=0}
states.push([len,tok,n,events.length,triggers])}
return {events,states}}
function all(rr,mm){let a=parse(rr,mm,"cover"),b=parse(rr,mm,"count"),f=parse(rr,mm,"fixed"),schedule=Array(rr.length).fill(0);for(let z of a.events)schedule[z.i]=1;let d=parse(rr,mm,"delayed",schedule);return [a,b,f,d]}
let fixtures=0,checks=0,different=0;
function test(mm){let rr=mm.map((_,i)=>i%3-1),a=all(rr,mm);let a1=a[0].events[0]?.i??Infinity,b1=a[1].events[0]?.i??Infinity;A(b1<=a1,"first cover implies count");different+= +(b1<a1);A(JSON.stringify(a[3].events.map(x=>[x.i,x.len]))===JSON.stringify(a[0].events.filter(x=>x.i+1<mm.length).map(x=>[x.i+1,x.len])),"same delay lengths");
for(let t=0;t<mm.length;t++){let b=all(rr.slice(0,t+1),mm.slice(0,t+1));for(let j=0;j<4;j++){A(String(a[j].states[t])===String(b[j].states.at(-1)),"prefix");checks++}}fixtures++}
for(let u=0;u<8**5;u++){let k=u,w=[];for(let i=0;i<5;i++){w.push(k%8);k=Math.floor(k/8)}test(w)}
for(let u=0;u<3**8;u++){let k=u,w=[];for(let i=0;i<8;i++){w.push([0,1,7][k%3]);k=Math.floor(k/3)}test(w)}
A(different>0,"not alias");let candles=[];for(let o=1;o<=4;o++)for(let c=1;c<=4;c++)for(let l=1;l<=4;l++)for(let h=1;h<=4;h++)if(l<=Math.min(o,c)&&h>=Math.max(o,c))candles.push({o,c,l,h});
let affine=0;let aff=a=>Object.fromEntries(Object.entries(a).map(([k,v])=>[k,3*v+5]));for(let a of candles)for(let b of candles){A(mark(a,b)===mark(aff(a),aff(b)),"affine");affine++}
const rr=rows.slice(1).map((z,i)=>z.c-rows[i].c),mm=rows.slice(1).map((z,i)=>mark(rows[i],z));
const [any,count,fixed,delay]=all(rr,mm);A(JSON.stringify(delay.events.map(x=>[x.i,x.len]))===JSON.stringify(any.events.filter(x=>x.i+1<rr.length).map(x=>[x.i+1,x.len])),"market delay");
function key(t){let x=+(rr[t-1]>0),a=any.states[t-1],b=count.states[t-1],c=fixed.states[t-1],d=delay.states[t-1],lag=any.states[t-2];A([a,b,c,d,lag].every(z=>z[0]>=2&&z[0]<=8),"warmup");let joint=q=>42*x+6*(q[0]-2)+q[1];return [x,8*x+a[2],7*x+a[0]-2,6*x+a[1],joint(a),joint(b),joint(c),joint(d),joint(lag)]}
let cases=[];for(let t=19;t<rows.length-1;t++){let states=[any,count,fixed,delay].map(q=>q.states[t-1]);cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,e:states.map(s=>s[3]),trig:states.map(s=>s[4])})}
let names=["LAST","AGE","LENGTH","EMIT","COVER","COUNT-CLOCK","FIX4","CLOCK-LAG","TOKEN-LAG"],sizes=[2,16,14,12,84,84,84,84,84];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});


let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsCOUNT:cmp(5),vsFIX:cmp(6),vsCLOCKLAG:cmp(7),vsTOKENLAG:cmp(8)}});out.push({lo,hi,n:y.length,cover_vs_count:te.filter(x=>x.k[4]!==x.k[5]).length,cover_vs_fixed:te.filter(x=>x.k[4]!==x.k[6]).length,cover_vs_clock:te.filter(x=>x.k[4]!==x.k[7]).length,clock_vs_token:te.filter(x=>x.k[7]!==x.k[8]).length,emissions:te.at(-1).e.map((v,j)=>v-te[0].e[j]),triggers:te.at(-1).trig.map((v,j)=>v-te[0].trig[j]),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,checks,affine,different,exact_delay_pairs:delay.events.length,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));

