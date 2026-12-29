function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
















const names=["LAST","COUNT","GLOBAL","SIGN","COUNT-BIN","COUNT-BIN-LAG30","COUNT-BIN-RECENT","COUNT-BIN-ANTI"];
const sizes=[2,18];
function feature(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c),a=Array.from({length:8},(_,k)=>sign(i-7+k));let s=a[7];return [s,9*s+sum(a)]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=feature(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
function predict(f,z,j){return +(f[j][z.k[j]]>.5)}

function qualifies(n,ct,dis,rep,har,weighted){return n>=12&&ct[0]>=4&&ct[1]>=4&&dis>=4&&rep-har>=2&&weighted>0}
function bin(z){let n=z.k[1]-9*z.k[0];return z.k[0]*3+(n<=3?0:n===4?1:2)}
let fixtures=0;for(let n of [11,12])for(let a of [3,4])for(let b of [3,4])for(let dis of [3,4])for(let rep of [1,2,3])for(let har of [0,1])for(let w of [-1,0,1]){A(qualifies(n,[a,b],dis,rep,har,w)===(n===12&&a===4&&b===4&&dis===4&&rep>=har+2&&w===1),"fixture");fixtures++}
let windows=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),full=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let by={};for(let z of tr){let year=new Date(z.d).getUTCFullYear();(by[year]??=[]).push(z)}
let eras=Object.entries(by).filter(([yr,z])=>z.length>=180).map(([yr,z])=>({yr:Number(yr),fit:fit(z)}));let models=[{id:"FULL-COUNT",f:full,j:1},...eras.flatMap(e=>[0,1].map(j=>({id:e.yr+"-"+j,f:e.fit,j})))];let all=names.map(()=>[]),chosen=names.map(()=>[]),active=names.map(()=>0),te0=cases.findIndex(z=>z.d===te[0].d);
function select(past,z,ctx){let p=past.filter(x=>ctx===0||ctx===1&&x.k[0]===z.k[0]||ctx===2&&bin(x)===bin(z)),ct=[0,0],n=[0,0];for(let x of past)n[x.y]++;for(let x of p)ct[x.y]++;if(p.length<12||ct.some(c=>c<4)||n.some(c=>!c))return -1;let best=-1,score=0;models.forEach((m,j)=>{let dis=0,r=0,h=0,w=0;for(let x of p){let base=predict(full,x,0),v=predict(m.f,x,m.j);if(v===base)continue;dis++;let sign=v===x.y?1:-1;r+=+(sign===1);h+=+(sign===-1);w+=sign/n[x.y]}if(qualifies(p.length,ct,dis,r,h,w)&&(w>score||w===score&&j>best)){score=w;best=j}});return best}
for(let i=0;i<te.length;i++){let z=te[i],at=te0+i,past=cases.slice(at-90,at),lag=cases.slice(at-120,at-30);A(past.length===90&&lag.length===90&&past[0].d>=bound&&lag[0].d>=bound&&past.at(-1).d<z.d,"time");let g=select(past,z,0),s=select(past,z,1),b=select(past,z,2),l=select(lag,z,2);let last=predict(full,z,0),cnt=predict(full,z,1),pred=j=>j<0?last:predict(models[j].f,z,models[j].j);let ps=[last,cnt,pred(g),pred(s),pred(b),pred(l),b>=0?predict(eras.at(-1).fit,z,1):last,b>=0?1-pred(b):last];let cs=[-1,0,g,s,b,l,b>=0?models.length-1:-1,b];ps.forEach((v,j)=>{all[j].push(v);chosen[j].push(cs[j]);if(cs[j]>=0)active[j]++})}
let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),active:active[j],switches:chosen[j].slice(1).filter((v,i)=>v!==chosen[j][i]).length,vsLAST:compare(0),vsCOUNT:compare(1),vsGLOBAL:compare(2),vsSIGN:compare(3),vsLAG:compare(5),vsRECENT:compare(6),vsANTI:compare(7)}});
windows.push({lo,hi,n:y.length,train:tr.length,models:models.length+1,results})}return{origins:cases.length,fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
