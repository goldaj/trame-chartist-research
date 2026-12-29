function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
















const names=["LAST-FULL","COUNT-FULL","BEST90","WORST90","GATE-3","GATE-2","GATE-1","GATE-3-LAG30","GATE-3-ANTI","GATE-3-RECENT"];
const sizes=[2,18];
function feature(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c),a=Array.from({length:8},(_,k)=>sign(i-7+k));let s=a[7];return [s,9*s+sum(a)]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=feature(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
function predict(f,z,j){return +(f[j][z.k[j]]>.5)}
function qualifies(d,n){return d.filter(x=>x>0).length>=n}
let synthetic=0;for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++){let d=[a,b,c];A(!qualifies(d,3)||qualifies(d,2),"nested");A(!qualifies(d,2)||qualifies(d,1),"nested2");A(qualifies(d,3)===(Math.min(...d)>0),"strict");synthetic++}
let out=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),full=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let by={};for(let z of tr){let year=new Date(z.d).getUTCFullYear();(by[year]??=[]).push(z)}
let eras=Object.entries(by).filter(([yr,z])=>z.length>=180).map(([yr,z])=>({yr:Number(yr),fit:fit(z)}));
let models=[{id:"FULL-COUNT",f:full,j:1},...eras.flatMap(e=>[0,1].map(j=>({id:e.yr+"-"+j,f:e.fit,j})))];let ids=models.map(m=>m.id),all=names.map(()=>[]),active=names.map(()=>0),chosen=names.map(()=>[]),te0=cases.findIndex(z=>z.d===te[0].d),maskCount=0,support=0;
function select(past){let base=past.map(z=>+(predict(full,z,0)===z.y));function ba(v,ys){let n=[0,0],s=[0,0];for(let i=0;i<ys.length;i++){n[ys[i]]++;s[ys[i]]+=v[i]}return n.every(x=>x>0)?(s[0]/n[0]+s[1]/n[1])/2:0}
let stats=models.map(m=>{let dv=past.map((z,i)=>+(predict(m.f,z,m.j)===z.y)-base[i]),ys=past.map(z=>z.y);return {total:ba(dv,ys),blocks:[0,1,2].map(b=>ba(dv.slice(30*b,30*(b+1)),ys.slice(30*b,30*(b+1))))}});
let order=stats.map((_,j)=>j).sort((a,b)=>stats[b].total-stats[a].total||b-a);
let best=order[0],worst=order.at(-1),gate=n=>order.find(j=>stats[j].total>0&&qualifies(stats[j].blocks,n))??-1;return [best,worst,gate(3),gate(2),gate(1)]}
for(let i=0;i<te.length;i++){let z=te[i],at=te0+i,past=cases.slice(at-90,at),lag=cases.slice(at-120,at-30);A(past.length===90&&lag.length===90&&past[0].d>=bound&&lag[0].d>=bound&&past.at(-1).d<z.d,"time");let [best,worst,g3,g2,g1]=select(past);let g3lag=select(lag)[2];let last=predict(full,z,0),cnt=predict(full,z,1),pred=j=>j<0?last:predict(models[j].f,z,models[j].j);let active3=g3>=0;let ps=[last,cnt,pred(best),pred(worst),pred(g3),pred(g2),pred(g1),pred(g3lag),active3?1-pred(g3):last,active3?predict(eras.at(-1).fit,z,1):last];
let cs=[-1,0,best,worst,g3,g2,g1,g3lag,g3,active3?models.length-1:-1];A((g3<0||g2>=0)&&(g2<0||g1>=0),"mask");if(active3)maskCount++;if(active3&&pred(g3)!==last)support++;
ps.forEach((v,j)=>{all[j].push(v);if(cs[j]>=0)active[j]++;chosen[j].push(cs[j])})}
let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{const ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),active:active[j],switches:chosen[j].slice(1).filter((v,i)=>v!==chosen[j][i]).length,vsLAST:compare(0),vsCOUNT:compare(1),vsBEST:compare(2),vsLAG:compare(7),vsANTI:compare(8),vsRECENT:compare(9)}});
out.push({lo,hi,n:y.length,train:tr.length,models:ids,maskCount,support,results})}return{origins:cases.length,synthetic,prefix,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
