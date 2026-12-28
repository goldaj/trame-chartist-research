function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

function median(a){let b=a.slice().sort((x,y)=>x-y),n=b.length;return (b[(n-1)>>1]+b[n>>1])/2}
function fields(w){
 let u=w.filter(x=>x>0),d=w.filter(x=>x<0).map(x=>-x),p=0;
 for(let a of u)for(let b of d)p+=Math.sign(a-b);
 return [Math.sign(u.length-d.length),Math.sign(sum(w)),u.length&&d.length?Math.sign(Math.max(...u)-Math.max(...d)):0,u.length&&d.length?Math.sign(median(u)-median(d)):0,Math.sign(p),+(u.length>0&&d.length>0)]
}
function rotate(w){let b=w.filter(x=>x!==0).map(Math.abs);if(!b.length)return w.slice();b.unshift(b.pop());let i=0;return w.map(x=>x===0?0:Math.sign(x)*b[i++])}
let fixtures=0,netdiff=0,meddiff=0,rotDiff=0;
for(let i=0;i<5**6;i++){let w=[],k=i;for(let j=0;j<6;j++){w.push(k%5-2);k=Math.floor(k/5)}
let a=fields(w),b=fields(w.slice().reverse()),z=fields(w.map(x=>-x)),r=rotate(w);A(String(a)===String(b),"reverse");A(z.slice(0,5).every((x,j)=>x===-a[j])&&z[5]===a[5],"reflect");A(String(a)===String(fields(w.map(x=>3*x))),"scale");A(String(w.map(Math.sign))===String(r.map(Math.sign))&&String(w.map(Math.abs).sort())===String(r.map(Math.abs).sort()),"margins");
netdiff+=+(a[1]!==a[4]);meddiff+=+(a[3]!==a[4]);rotDiff+=+(a[4]!==fields(r)[4]);fixtures++}
const rr=rows.map((z,i)=>i?Math.log(z.c/rows[i-1].c):0);
function key(t){let w=rr.slice(t-15,t+1),f=fields(w),rot=fields(rotate(w)),lag=fields(rr.slice(t-16,t)),x=+(rows[t].c>rows[t-1].c);
return {k:[x,3*x+f[0]+1,3*x+f[1]+1,3*x+f[2]+1,3*x+f[3]+1,3*x+f[4]+1,9*x+3*(f[0]+1)+f[4]+1,3*x+rot[4]+1,3*x+lag[4]+1],cross:f[5]}}
let cases=[];for(let t=18;t<rows.length-1;t++){cases.push({...key(t),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","COUNT","NET","MAX","MED","PAIR","JOINT","ROT","LAG"],sizes=[2,6,6,6,6,6,18,6,6];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),raw_delta:sum(diff)/diff.length,lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsCOUNT:cmp(1),vsNET:cmp(2),vsROT:cmp(7),vsLAG:cmp(8)}});out.push({lo,hi,n:y.length,pair_vs_net:te.filter(x=>x.k[5]!==x.k[2]).length,pair_vs_med:te.filter(x=>x.k[5]!==x.k[4]).length,pair_vs_rot:te.filter(x=>x.k[5]!==x.k[7]).length,pair_vs_lag:te.filter(x=>x.k[5]!==x.k[8]).length,without_cross:te.filter(x=>!x.cross).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,netdiff,meddiff,rotDiff,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));