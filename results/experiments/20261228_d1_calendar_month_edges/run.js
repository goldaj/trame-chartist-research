function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}










function calendar(ms){
 let d=new Date(ms),y=d.getUTCFullYear(),m=d.getUTCMonth(),day=d.getUTCDate(),length=new Date(Date.UTC(y,m+1,0)).getUTCDate();
 let dist=length-day;
 return {edge:day<=3?0:dist<3?2:1,quarter:(m%3===2&&dist<3)?1:0,week:d.getUTCDay()===0||d.getUTCDay()===6?1:0,dow:d.getUTCDay()}
}
const names=["LAST","WEEKEND","WEEKDAY","MONTH-EDGE","EDGE-WEEK","EDGE-LAG7","QUARTER"],sizes=[2,4,14,6,12,6,4];
function key(l,ms){let c=calendar(ms),p=calendar(ms-7*86400000);return [l,2*l+c.week,7*l+c.dow,3*l+c.edge,6*l+2*c.edge+c.week,3*l+p.edge,2*l+c.quarter]}
let fixtures=0,hs=[0,0,0],quarter=0;
for(let ms=Date.UTC(2000,0,1);ms<Date.UTC(2028,0,1);ms+=86400000){let c=calendar(ms);A(c.edge>=0&&c.edge<=2,"edge");A(!c.quarter||c.edge===2,"quarter");A(c.dow===calendar(ms-7*86400000).dow,"weekday placebo");for(let l=0;l<=1;l++)A(key(l,ms).every((k,j)=>k>=0&&k<sizes[j]),"alphabet");hs[c.edge]++;quarter+=c.quarter;fixtures++}
A(quarter===28*12,"three end dates per quarter");
const dirs=rows.slice(1).map((x,i)=>+(x.c>rows[i].c));const cases=[];
for(let t=8;t<rows.length-1;t++){let d=rows[t+1].d,k=key(dirs[t-1],d),q=calendar(d);cases.push({k,y:dirs[t],d,len:q.edge,complete:q.edge!==1})}
A(cases.every(c=>c.k.every((k,j)=>k>=0&&k<sizes[j])),"alphabet");
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsWEEKEND:compare(1),vsWEEKDAY:compare(2),vsEDGE:compare(3),vsLAG:compare(5)}});out.push({lo,hi,n:y.length,train:tr.length,closed:te.filter(x=>x.complete).length,durations:Array.from({length:17},(_,j)=>te.filter(x=>x.len===j).length),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}

return{fixtures,quarter,hist:hs,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
