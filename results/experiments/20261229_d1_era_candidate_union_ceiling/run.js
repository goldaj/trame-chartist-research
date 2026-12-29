function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
















const sizes=[2,18];
function feature(i,rs){let sign=j=>+(rs[j].c>rs[j-1].c),a=Array.from({length:8},(_,k)=>sign(i-7+k));let s=a[7];return [s,9*s+sum(a)]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=feature(i,rows);if(i%31===0){A(JSON.stringify(k)===JSON.stringify(feature(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}
function predict(f,z,j){return +(f[j][z.k[j]]>.5)}

let fixtures=0;for(let y of [0,1])for(let b of [0,1])for(let a of [0,1])for(let c of [0,1]){let single=Math.max(+(b===y),+(a===y)),both=Math.max(single,+(c===y));A(both>=single&&single>=+(b===y),"union");fixtures++}
let windows=[];
for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),full=fit(tr),te=cases.filter(x=>x.d>=start&&x.d<end);let by={};for(let z of tr){let year=new Date(z.d).getUTCFullYear();(by[year]??=[]).push(z)}
let eras=Object.entries(by).filter(([yr,z])=>z.length>=180).map(([yr,z])=>({yr:Number(yr),fit:fit(z)}));let models=[{id:"FULL-COUNT",f:full,j:1},...eras.flatMap(e=>[0,1].map(j=>({id:e.yr+"-"+j,f:e.fit,j})))];
let preds=models.map(m=>te.map(z=>predict(m.f,z,m.j))),base=te.map(z=>predict(full,z,0)),y=te.map(z=>z.y),ix=y.map((_,i)=>i),te0=cases.findIndex(z=>z.d===te[0].d);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return n.every(x=>x>0)?(k[0]/n[0]+k[1]/n[1])/2:0}
function pastBA(p,m){let n=[0,0],s=[0,0];for(let z of p){n[z.y]++;s[z.y]+=+(predict(m.f,z,m.j)===z.y)-+(predict(full,z,0)===z.y)}return n.every(x=>x>0)?(s[0]/n[0]+s[1]/n[1])/2:0}
let gate=te.map((z,i)=>{let past=cases.slice(te0+i-90,te0+i);A(past.length===90&&past[0].d>=bound&&past.at(-1).d<z.d,"time");return models.map((m,j)=>pastBA(past,m)>0&&[0,1,2].every(b=>pastBA(past.slice(30*b,30*b+30),m)>0)?j:-1).filter(j=>j>=0)});
let baseOK=base.map((v,i)=>+(v===y[i])),baseBA=ba(baseOK,ix),months=[...new Set(te.map(z=>new Date(z.d).toISOString().slice(0,7)))];
let arms=[["LAST",()=>[]],["LAST-ERA",()=>models.map((m,j)=>m.j===0?j:-1).filter(j=>j>=0)],["COUNT-ERA",()=>models.map((m,j)=>m.j===1?j:-1).filter(j=>j>=0)],["ALL",()=>models.map((_,j)=>j)],["GATED-UNION",i=>gate[i]]];
let results=arms.map(([name,selector])=>{let eligible=ix.map(i=>selector(i)),oracle=ix.map(i=>Math.max(baseOK[i],...eligible[i].map(j=>+(preds[j][i]===y[i])))),score=ba(oracle,ix),repairs=oracle.filter((v,i)=>v>baseOK[i]).length,remaining=oracle.filter(v=>!v).length;
let loo=months.map(m=>ba(oracle,ix.filter(i=>!new Date(te[i].d).toISOString().startsWith(m))));let delta=score-baseBA;return {name,ba:score,delta,repairs,remaining,active:eligible.filter(a=>a.length).length,required:delta>0?(.6-baseBA)/delta:null,looMin:Math.min(...loo),looMax:Math.max(...loo)}});
A(results[3].ba>=Math.max(results[1].ba,results[2].ba,results[4].ba)-1e-12,"ceiling");windows.push({lo,hi,n:y.length,train:tr.length,models:models.length+1,signatures:new Set([base,...preds].map(a=>a.join(""))).size,results})}return {origins:cases.length,prefix,fixtures,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
