function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}











const sq=x=>x*x;
function transform(x){
 let tot=sum(x),E1=4*sum([0,2,4,6].map(i=>sq(x[i+1]-x[i]))),E2=2*sum([0,4].map(i=>sq(x[i+2]+x[i+3]-x[i]-x[i+1]))),c=sum(x.slice(4))-sum(x.slice(0,4)),E3=sq(c),e=[E1,E2,E3],m=Math.max(...e),indices=e.map((v,i)=>v===m?i:-1).filter(i=>i>=0);
 A([tot,E1,E2,E3,c].every(Number.isSafeInteger),"integer");A(8*sum(x.map(sq))===sq(tot)+E1+E2+E3,"energy");
 return {e,c,high:+(E1>E2+E3),win:indices.length===1?indices[0]:3}
}
let fixtures=0,rotationDiff=0,winCounts=[0,0,0,0];
for(let w=0;w<6561;w++){let v=w,x=[];for(let i=0;i<8;i++){x.push(v%3-1);v=Math.floor(v/3)}let a=transform(x),b=transform([...x].reverse()),c=transform(x.map(t=>-t)),d=transform(x.map(t=>2*t)),r=transform([...x.slice(1),x[0]]);A(JSON.stringify(a.e)===JSON.stringify(b.e)&&b.c===-a.c,"reversal");A(JSON.stringify(a.e)===JSON.stringify(c.e)&&c.c===-a.c,"reflection");A(d.e.every((z,i)=>z===4*a.e[i])&&d.c===2*a.c&&d.win===a.win,"scale");A(a.win===b.win,"winner");rotationDiff+=+(a.high!==r.high);winCounts[a.win]++;fixtures++}
A(fixtures===6561&&rotationDiff>0,"fixture");
const names=["LAST","COUNT","NET","HIGH","WIN","COARSE","JOINT","ROT","LAG"],sizes=[2,18,4,4,8,4,8,4,4];
const R=rows.map((x,i)=>i===0?0:Math.round(10000*(x.c-rows[i-1].c)/rows[i-1].c));
let cases=[];for(let t=38;t<rows.length-1;t++){
 const a=rows[t],b=rows[t-1],s=+(a.c>b.c),x=R.slice(t-7,t+1),H=transform(x),rot=transform([...x.slice(1),x[0]]),lag=transform(R.slice(t-8,t));let k=[s,9*s+x.filter(v=>v>0).length,2*s+ +(sum(x)>0),2*s+H.high,4*s+H.win,2*s+ +(H.c>0),4*s+2*H.high+ +(H.c>0),2*s+rot.high,2*s+lag.high];
 A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet");cases.push({k,y:+(rows[t+1].c>a.c),d:rows[t+1].d})
}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsCOUNT:compare(1),vsNET:compare(2),vsROT:compare(7),vsLAG:compare(8)}});out.push({lo,hi,n:y.length,train:tr.length,high:te.filter(x=>x.k[3]%2).length,highRotDisagree:te.filter(x=>x.k[3]%2!==x.k[7]%2).length,highLagDisagree:te.filter(x=>x.k[3]%2!==x.k[8]%2).length,winners:[0,1,2,3].map(p=>te.filter(x=>x.k[4]%4===p).length),classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}

return{fixtures,rotationDiff,winCounts,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
