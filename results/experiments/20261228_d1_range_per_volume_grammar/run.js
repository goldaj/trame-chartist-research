function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
const med=a=>{let b=a.slice().sort((x,y)=>x-y);return (b[3]+b[4])/2};
function fields(r,v){
 let q=r.map((x,i)=>v[i]>0?x/v[i]:null),j=8;
 let valid=v.every(x=>x>0),rhi=+(r[j]>med(r.slice(0,8))),vhi=+(v[j]>med(v.slice(0,8))),rati=valid?+(q[j]>med(q.slice(0,8))):2;
 return [rhi,vhi,rati]}
let fixtures=0;for(let i=0;i<256;i++)for(let j=0;j<16;j++){let r=Array.from({length:9},(_,k)=>1+((i>>(k%8))&1)),v=Array.from({length:9},(_,k)=>1+((j>>(k%4))&1));let q=fields(r,v);A(String(q)===String(fields(r.map(x=>4*x),v.map(x=>2*x))),"scale");let z=v.slice();z[j%9]=0;A(fields(r,z)[2]===2,"zero volume");fixtures++}
const rr=rows.map(z=>(z.h-z.l)/z.c);
function key(t){let r=rr.slice(t-8,t+1),v=rows.slice(t-8,t+1).map(z=>z.v),a=fields(r,v),rot=fields(r,[v[8],...v.slice(0,8)]),lag=fields(rr.slice(t-9,t),rows.slice(t-9,t).map(z=>z.v)),x=+(rows[t].c>rows[t-1].c);
return [x,2*x+a[0],2*x+a[1],4*x+2*a[0]+a[1],3*x+a[2],12*x+6*a[0]+3*a[1]+a[2],3*x+rot[2],3*x+lag[2]]}
let cases=[];for(let t=10;t<rows.length-1;t++){cases.push({k:key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","RANGE","VOLUME","PAIR","RATIO","JOINT","ROT","LAG"],sizes=[2,4,4,8,6,24,6,6];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsPAIR:cmp(3),vsRATIO:cmp(4),vsROT:cmp(6),vsLAG:cmp(7)}});out.push({lo,hi,n:y.length,ratio_vs_rot:te.filter(x=>x.k[4]!==x.k[6]).length,ratio_vs_lag:te.filter(x=>x.k[4]!==x.k[7]).length,unknown_ratio:te.filter(x=>x.k[4]%3===2).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));