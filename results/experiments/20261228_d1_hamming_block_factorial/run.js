function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4],v:+a[5]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isFinite(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function med(a){let b=a.slice().sort((x,y)=>x-y);return (b[(b.length-1)>>1]+b[b.length>>1])/2}
const rr=rows.map((r,i)=>i?Math.log(r.c/rows[i-1].c):0),vol=rows.map(r=>r.v),rg=rows.map(r=>Math.log(r.h/r.l)),abs=rr.map(Math.abs),sign=rows.map((r,i)=>i?+(r.c>rows[i-1].c):0);
let cases=[];
for(let t=33;t<rows.length-1;t++){
 let a=+(abs[t]>med(abs.slice(t-32,t))),v=+(vol[t]>med(vol.slice(t-32,t))),g=+(rg[t]>med(rg.slice(t-32,t))),p=+(rows[t].c>(rows[t].h+rows[t].l)/2),word=sign.slice(t-7,t).reduce((s,z)=>2*s+z,0);
 let l=sign[t],y=sign[t+1],x=[...sign.slice(t-7,t),a,v,g,p];
 cases.push({d:rows[t+1].d,x,l,y,k:(2*word+l)*16+8*a+4*v+2*g+p})
}


function pop(x){let n=0;while(x){n+=x&1;x>>>=1}return n}
function diffuse(f,d,lambda,skip=0){
let a=f.slice();for(let j=0;j<d;j++)if(!(skip&(1<<j))){let bit=1<<j;for(let i=0;i<a.length;i++)if(!(i&bit)){let x=a[i],y=a[i|bit];a[i]=x+lambda*y;a[i|bit]=y+lambda*x}}return a}
let fixtures=0;for(let d=1;d<=6;d++)for(let lam of [.25,.5])for(let skip of [0,1<<(d-1)]){let n=1<<d,f=Array.from({length:n},(_,i)=>(i*7+3)%11),a=diffuse(f,d,lam,skip);for(let i=0;i<n;i++){let b=sum(f.map((v,j)=>((i^j)&skip)?0:v*lam**pop(i^j)));A(Math.abs(a[i]-b)<1e-10,"exact kernel");fixtures++}}
const names=["LAST","LOOKUP","HISTORY","CANDLE","BOTH-LOCK","BOTH","HISTORY-REV"];let out=[];
function revkey(x){let low=x&15,word=x>>4,last=word&1,rest=word>>1,rev=0;for(let j=0;j<7;j++){rev=2*rev+(rest&1);rest>>=1}return ((2*rev+last)<<4)|low}
for(let lo of [2015,2016,2017,2018,2019,2020]){
let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));
let n=[0,1].map(y=>tr.filter(z=>z.y===y).length);function fit(j){let k=j===0?2:4096,fs=[0,1].map(y=>{let f=Array(k).fill(4/k);for(let z of tr)if(z.y===y)f[j===0?z.l:z.k]++;let mask=j===2||j===6?31:j===3?4080:j===4?16:0;let a=j<2?f:diffuse(f,12,.5,mask),norm=sum(a);return a.map(v=>v/norm)});return fs[1].map((v,i)=>v/(v+fs[0][i]))}
let probs=names.map((_,j)=>{let p=fit(j);return te.map(z=>p[j===0?z.l:j===6?revkey(z.k):z.k])}),y=te.map(z=>z.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,ba:ba(ok,ix),raw:sum(ok)/ok.length,balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsLookup:cmp(1),vsBothLock:cmp(4),vsHistory:cmp(2),vsCandle:cmp(3)}});out.push({lo,hi,train:tr.length,n:y.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),support:new Set(tr.map(z=>z.k)).size,unseen:te.filter(z=>!new Set(tr.map(z=>z.k)).has(z.k)).length,results})
}return {fixtures,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));