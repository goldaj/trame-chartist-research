function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}




function content(w){let p=0,a=0;for(let v of w){p+=v;a+=p}let q=w.slice().sort((x,y)=>x-y),n=q.length,md=n%2?q[(n-1)/2]:q[n/2-1]+q[n/2];return 9*(Math.sign(p)+1)+3*(Math.sign(md)+1)+Math.sign(2*a-(n+1)*p)+1}


function perm(w){let p=[0,1,2];for(let x of w){if(x>0)[p[0],p[1]]=[p[1],p[0]];else if(x<0)[p[1],p[2]]=[p[2],p[1]]}return p}
function brute(w){return [0,1,2].map(j=>{let k=j;for(let i=w.length-1;i>=0;i--){let x=w[i];if(x>0&&k<2)k=1-k;else if(x<0&&k>0)k=3-k}return k})}
function ident(w){return String(perm(w))==="0,1,2"}
function cert(w){return [ident(w),w.filter(v=>v>0).length%2===0&&w.filter(v=>v<0).length%2===0,sum(w.map(Math.sign))===0]}
function parse(w,policy,clock=null){let word=[],out=[],events=[],last=0,len=0;for(let i=0;i<w.length;i++){if(policy==="CLOCK-LAG"&&i===0){out.push([0,0]);continue}word.push(w[i]);let n=word.length,cur=cert(word),fire=n>=4&&typeof policy==="number"&&cur[policy];let close=policy==="FIX4"?n===4:policy==="CLOCK-LAG"?!!clock[i-1]:fire||n===8;if(close){A(n>=4&&n<=8,"size");last=content(word);len=n;events.push(i);word=[]}out.push([last,len])}return {out,events}}
function all(w){let a=parse(w,0),clock=Array(w.length).fill(0);for(let i of a.events)clock[i]=1;let r=[a,parse(w,1),parse(w,2),parse(w,"FIX4"),parse(w,"CLOCK-LAG",clock)];A(String(r[4].events)===String(a.events.filter(i=>i+1<w.length).map(i=>i+1)),"delay");return r}
A(ident([1,1])&&ident([-1,-1])&&ident([1,-1,1,-1,1,-1])&&!ident([1,-1,1,-1])&&cert([1,-1,1,-1])[1]&&!cert([1,-1,1,-1,1,-1])[1],"relations");
let fixtures=0,checks=0,diffs=[0,0,0],delays=0;for(let i=0;i<3**8;i++){let w=[],k=i;for(let j=0;j<8;j++){w.push(k%3-1);k=Math.floor(k/3)}let a=all(w),b=all(w.map(v=>-v));for(let j=0;j<3;j++)diffs[j]+=+(String(a[0].events)!==String(a[j+1].events));delays+=a[4].events.length;for(let j=1;j<=8;j++){let v=w.slice(0,j);A(String(perm(v))===String(brute(v)),"permutation");let u=all(v);A(a.every((q,k)=>String(q.out[j-1])===String(u[k].out.at(-1))),"prefix");A(a.every((q,k)=>String(q.events)===String(b[k].events)),"invariance");checks++}fixtures++}A(diffs.every(x=>x>0),"separation");
let rr=rows.slice(1).map((z,i)=>z.c-rows[i].c),a=all(rr),cases=[];for(let t=19;t<rows.length-1;t++){let i=t-1,x=+(rr[i]>0),p=a.map(r=>r.out[i]),lag=a[0].out[i-1];A([...p,lag].every(x=>x[1]>=4&&x[1]<=8),"warmup");let joint=q=>135*x+27*(q[1]-4)+q[0];cases.push({k:[x,5*x+p[0][1]-4,...p.map(joint),joint(lag)],y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","AGE","S3","ABEL","RANK","FIX4","CLOCK-LAG","TOKEN-LAG"],sizes=[2,10,270,270,270,270,270,270];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),raw:sum(ok)/ok.length,vsLAST:cmp(0),vsABEL:cmp(3),vsRANK:cmp(4),vsFIX:cmp(5),vsCLOCK:cmp(6)}});out.push({lo,hi,n:y.length,route_vs:[3,4,5,6,7].map(j=>te.filter(x=>x.k[2]!==x.k[j]).length),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {market:{early:a.map(r=>r.events.filter((e,i)=>e-(i?r.events[i-1]:-1)<8).length),sameS3:a.map(r=>String(r.events)===String(a[0].events))},fixtures,checks,diffs,delays,delay_events:a[4].events.length,closures:a.map(x=>x.events.length),windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
