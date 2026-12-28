function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}











function flow(x){let runs=[],run=0,prev=-1,last=0,age=9,frames=[];for(let i=0;i<x.length;i++){let b=x[i],event=0,ready=0,lag=last;if(i&&b!==prev){runs.push(run);run=0;if(runs.length>=3){ready=1;let [a,b,c]=runs.slice(-3);event=a<b&&b<c?1:a>b&&b>c?2:0}}run++;prev=b;if(event){last=event;age=0}else age=Math.min(age+1,9);frames.push({event,ready,last,age,run,lag})}return frames}
function age3(a){return a===0?0:a<=3?1:a<=8?2:3}
function run3(a){return a===1?0:a<=3?1:2}
let fixtures=0,events=0,prefixes=0,up=0,down=0,different=0;
for(let w=0;w<4096;w++){let x=Array.from({length:12},(_,i)=>(w>>i)&1),a=flow(x),b=flow(x.map(v=>1-v)),r=flow([...x].reverse());A(JSON.stringify(a)===JSON.stringify(b),"sign inversion");for(let t=1;t<=x.length;t++){A(JSON.stringify(flow(x.slice(0,t)))===JSON.stringify(a.slice(0,t)),"prefix");prefixes++}for(let f of a){A(!f.event||f.ready&&f.run===1,"closure");events+=+(f.event!==0);up+=+(f.event===1);down+=+(f.event===2)}different+=+(a.at(-1).last!==r.at(-1).last);fixtures++}
A(fixtures===4096&&up>0&&down>0&&different>0,"support");
const names=["LAST","COUNT8","RUNAGE","ALL3","EVENT","LASTTYPE","LASTAGE","JOINT","LAGTYPE"],sizes=[2,18,6,4,6,6,8,24,6]
let x=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),frames=flow(x),cases=[];
for(let t=38;t<rows.length-1;t++){let s=x[t-1],f=frames[t-1],a=age3(f.age),k=[s,9*s+sum(x.slice(t-8,t)),3*s+run3(f.run),2*s+f.ready,3*s+f.event,3*s+f.last,4*s+a,12*s+4*f.last+a,3*s+f.lag];A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet");cases.push({k,y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,f})}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsCOUNT:compare(1),vsRUNAGE:compare(2),vsALL3:compare(3),vsAGE:compare(6),vsLAG:compare(8)}});out.push({lo,hi,n:y.length,train:tr.length,events:te.filter(x=>x.f.event).length,up:te.filter(x=>x.f.event===1).length,down:te.filter(x=>x.f.event===2).length,ready:te.filter(x=>x.f.ready).length,remembered:te.filter(x=>x.f.last&&x.f.age<=8).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}

return{fixtures,prefixes,events,up,down,different,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
