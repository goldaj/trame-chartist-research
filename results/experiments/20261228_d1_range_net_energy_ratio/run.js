function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}










function energy(a){
 let rng2=0,net2=0;
 for(let i=1;i<a.length;i++){let q=Math.log(a[i].h/a[i].l),p=Math.log(a[i].c/a[i-1].c);rng2+=q*q;net2+=p*p}
 return [rng2,net2,Math.log((rng2+1e-12)/(net2+1e-12))]
}
function median(a){let b=a.slice().sort((x,y)=>x-y),n=b.length;return n%2?b[n>>1]:(b[n/2-1]+b[n/2])/2}
function compare(x,b){return x<b?0:x>b?2:1}
function token(e,t){let b=e.slice(t-30,t);return [0,1,2].map(j=>compare(e[t][j],median(b.map(x=>x[j]))))}
const names=["LAST","RANGE","NET","RATIO","JOINT","LAG-RATIO","RELATIVE"],sizes=[2,6,6,6,18,6,6];
function key(l,now,prev){let [r,n,q]=now,rel=compare(r,n);return[l,3*l+r,3*l+n,3*l+q,9*l+3*r+n,3*l+prev[2],3*l+rel]}
let fixtures=0,maxerr=0;let rngtest=rng(20261228);
for(let z=0;z<4096;z++){let a=Array.from({length:8},()=>{let l=1+Math.floor(10*rngtest()),h=l+Math.floor(5*rngtest()),c=l+Math.floor((h-l+1)*rngtest());return{l,h,c}}),x=energy(a),y=energy(a.map(q=>({l:10*q.l,h:10*q.h,c:10*q.c})));A(x.every(Number.isFinite)&&x[0]>=0&&x[1]>=0,"energy");maxerr=Math.max(maxerr,...x.map((v,i)=>Math.abs(v-y[i])));A(x.every((v,i)=>Math.abs(v-y[i])<1e-12),"scale");fixtures++}
const dirs=rows.slice(1).map((x,i)=>+(x.c>rows[i].c));const e=[];for(let t=7;t<rows.length;t++)e.push(energy(rows.slice(t-7,t+1)));const cases=[];
for(let t=38;t<rows.length-1;t++){let now=token(e,t-7),prev=token(e,t-8),k=key(dirs[t-1],now,prev);cases.push({k,y:dirs[t],d:rows[t+1].d,len:now[2],complete:now[0]!==now[1]})}
A(cases.every(c=>c.k.every((k,j)=>k>=0&&k<sizes[j])),"alphabet");
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsRANGE:compare(1),vsNET:compare(2),vsJOINT:compare(4),vsLAG:compare(5),vsRELATIVE:compare(6)}});out.push({lo,hi,n:y.length,train:tr.length,closed:te.filter(x=>x.complete).length,durations:Array.from({length:17},(_,j)=>te.filter(x=>x.len===j).length),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}

return{fixtures,maxerr,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
