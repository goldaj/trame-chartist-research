function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}












function fractionLess(a,b){return a[0]*b[1]<b[0]*a[1]}
function high(a,b){return +(b.filter(v=>fractionLess(v,a)).length*2>b.length)}
function flow(x){let out=[],values=[],shifted=[];for(let t=0;t<x.length;t++){let n=0,c=0;for(let j=Math.max(1,t-32);j<t;j++){if(x[j-1]===x[t-1]){n++;c+=+(x[j]===x[t])}}let a=n-c+1,b=n+2;let v=[[a,b],[1,b+1],[a,b*(b+1)]];if(t>0){A(a>0&&a<b,"surprise");A((c+2)*b-(c+1)*(b+1)===a,"innovation identity")}let past=values.slice(-7),bits=v.map((z,k)=>high(z,past.map(p=>p[k])));let r0=t?values.at(-1)[1]:v[1],rv=[a*r0[0],b*r0[1]],rot=high(rv,shifted.slice(-7));out.push({bits,rot,n,c});values.push(v);shifted.push(rv)}return out}
let fixtures=0,prefixes=0,different=0;for(let w=0;w<512;w++){let x=Array.from({length:9},(_,i)=>(w>>i)&1),a=flow(x),b=flow(x.map(v=>1-v));A(JSON.stringify(a)===JSON.stringify(b),"complement");for(let t=1;t<=9;t++){A(JSON.stringify(flow(x.slice(0,t)))===JSON.stringify(a.slice(0,t)),"prefix");prefixes++}different+=+(a.at(-1).bits[2]!==a.at(-1).bits[0]);fixtures++}
A(fixtures===512&&different>0,"support");
const names=["LAST","COUNT8","SURP","RATE","MAG","JOINT","LAG","ROT"],sizes=[2,18,4,4,4,8,4,4];
const x=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),f=flow(x);
let cases=[];for(let t=38;t<rows.length-1;t++){let s=x[t-1],z=f[t-1],k=[s,9*s+sum(x.slice(t-8,t)),2*s+z.bits[0],2*s+z.bits[1],2*s+z.bits[2],4*s+2*z.bits[0]+z.bits[1],2*s+f[t-2].bits[2],2*s+z.rot];A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet");cases.push({k,y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsCOUNT:compare(1),vsSURP:compare(2),vsRATE:compare(3),vsMAG:compare(4),vsLAG:compare(6),vsROT:compare(7)}});out.push({lo,hi,n:y.length,train:tr.length,magSurpDiff:te.filter(x=>x.k[4]%2!==x.k[2]%2).length,magRateDiff:te.filter(x=>x.k[4]%2!==x.k[3]%2).length,lagDiff:te.filter(x=>x.k[4]%2!==x.k[6]%2).length,rotDiff:te.filter(x=>x.k[4]%2!==x.k[7]%2).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return{fixtures,prefixes,different,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
