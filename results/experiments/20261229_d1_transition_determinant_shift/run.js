function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}












function table(x,i,n){let a=[0,0,0,0];for(let j=i-n+1;j<=i;j++)a[2*x[j-1]+x[j]]++;A(sum(a)===n,"table");return a}
function stats(a,n){let p=a[0]+a[3],m=a[1]+a[3],det=a[0]*a[3]-a[1]*a[2];A(det===n*a[3]-(a[2]+a[3])*(a[1]+a[3]),"det identity");return[det,p,m]}
function tern(a){return Math.sign(a)+1}
function token(x,t,n){let a=table(x,t-n,n),b=table(x,t,n),u=stats(a,n),v=stats(b,n);return [tern(v[0]-u[0]),tern(v[1]-u[1]),tern(v[2]-u[2]),+(sum(b.map((z,k)=>Math.abs(z-a[k])))>=n)]}
let fixtures=0,prefixes=0,different=0;for(let w=0;w<1024;w++){let x=Array.from({length:10},(_,i)=>(w>>i)&1);for(let t=8;t<10;t++){let a=token(x,t,4),b=token(x.map(v=>1-v),t,4);A(a[0]===b[0]&&a[1]===b[1]&&a[2]===2-b[2]&&a[3]===b[3],"complement");A(JSON.stringify(token(x.slice(0,t+1),t,4))===JSON.stringify(a),"causal");different+=+(a[0]!==a[1]);prefixes++}fixtures++}
A(fixtures===1024&&different>0,"support");
const names=["LAST","COUNT8","DET","PERSIST","MARG","TV","JOINT","LAG"],sizes=[2,18,6,6,6,4,18,6];
const x=rows.slice(1).map((r,i)=>+(r.c>rows[i].c));
let cases=[];for(let t=38;t<rows.length-1;t++){let s=x[t-1],z=token(x,t-1,16),lag=token(x,t-2,16)[0],k=[s,9*s+sum(x.slice(t-8,t)),3*s+z[0],3*s+z[1],3*s+z[2],2*s+z[3],9*s+3*z[0]+z[2],3*s+lag];A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet");cases.push({k,y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsCOUNT:compare(1),vsDET:compare(2),vsPERSIST:compare(3),vsMARG:compare(4),vsTV:compare(5),vsLAG:compare(7)}});out.push({lo,hi,n:y.length,train:tr.length,detPersistDiff:te.filter(x=>x.k[2]!==x.k[3]).length,detMargDiff:te.filter(x=>x.k[2]!==x.k[4]).length,detLagDiff:te.filter(x=>x.k[2]!==x.k[7]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return{fixtures,prefixes,different,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
