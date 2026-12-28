function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function race(w){
 let u=[],d=[],hit=0,age=0;
 for(let j=0;j<w.length;j++){
  u.push(1);d.push(1);
  for(let i=0;i<j;i++){if(w[i]<w[j])u[j]=Math.max(u[j],u[i]+1);if(w[i]>w[j])d[j]=Math.max(d[j],d[i]+1)}
  if(!hit&&(u[j]>=4||d[j]>=4)){hit=+(u[j]>=4)+2*+(d[j]>=4);age=j-2;break}
 }
 return {hit,age}
}
let fixtures=0,states=new Set();
for(let k=0;k<256;k++){let w=[0];for(let j=0;j<8;j++)w.push(w.at(-1)+((k>>j)&1?1:-1));let a=race(w),b=race(w.map(v=>-v)),c=race(w.map(v=>3*v+2));A(b.hit===(a.hit===1?2:a.hit===2?1:a.hit)&&b.age===a.age&&c.hit===a.hit&&c.age===a.age,"reflection and scale"); if(a.hit){let end=a.age+2;A(race(w.slice(0,end)).hit===0&&race(w.slice(0,end+1)).hit===a.hit,"minimal prefix");let z=race([...w.slice(0,end+1),99,-99]);A(z.hit===a.hit&&z.age===a.age,"prefix stable")}
 states.add(a.hit+","+a.age);fixtures++;
}
function key(w,lag){let last=+(w[8]>w[7]),a=race(w),b=race([w[0],...w.slice(1,8).reverse(),w[8]]),c=race(lag);let rises=w.slice(1).filter((v,i)=>v>w[i]).length;return [last,9*last+rises,4*last+a.hit,7*last+a.age,28*last+7*a.hit+a.age,28*last+7*b.hit+b.age,28*last+7*c.hit+c.age]}
let cases=[];for(let t=9;t<rows.length-1;t++){let w=rows.slice(t-8,t+1).map(z=>Math.log(z.c)),lag=rows.slice(t-9,t).map(z=>Math.log(z.c));cases.push({k:key(w,lag),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let names=["LAST","BAG","RACE","TIME","JOINT","REV","LAG"],sizes=[2,18,8,14,56,56,56];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:[0,1].map(k=>diff.filter((v,i)=>v===1&&y[i]===k).length),harms:[0,1].map(k=>diff.filter((v,i)=>v===-1&&y[i]===k).length),flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),balanced_nll:ba(probs[j].map((p,i)=>-Math.log(y[i]?p:1-p)),ix),vsLast:cmp(0),vsBAG:cmp(1),vsREV:cmp(5),vsLAG:cmp(6)}});out.push({lo,hi,n:y.length,joint_vs_rev:te.filter(x=>x.k[4]!==x.k[5]).length,joint_vs_lag:te.filter(x=>x.k[4]!==x.k[6]).length,nohit:te.filter(x=>x.k[2]%4===0).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,synthetic_states:[...states].sort(),windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));