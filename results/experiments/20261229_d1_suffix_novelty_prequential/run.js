function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}












function novelty(x,t){const n=Math.min(8,t+1),lo=Math.max(0,t-64);let match=[0,0,0];for(let k=1;k<=n;k++){let w=x.slice(t-k+1,t+1),rev=w.slice().reverse(),s=sum(w);let hit=[false,false,false];for(let j=Math.max(lo,k-1);j<t;j++){let v=x.slice(j-k+1,j+1);hit[0] ||= v.every((z,i)=>z===w[i]);hit[1] ||= v.every((z,i)=>z===rev[i]);hit[2] ||= sum(v)===s;if(hit.every(Boolean))break}for(let a=0;a<3;a++)if(hit[a])match[a]=k}return match}
function flow(x){return x.map((_,t)=>novelty(x,t))}
let fixtures=0,prefixes=0,different=0;for(let w=0;w<1024;w++){let x=Array.from({length:10},(_,i)=>(w>>i)&1),a=flow(x),b=flow(x.map(v=>1-v));A(JSON.stringify(a)===JSON.stringify(b),"complement");for(let t=1;t<=10;t++){A(JSON.stringify(flow(x.slice(0,t)))===JSON.stringify(a.slice(0,t)),"prefix");A(a[t-1][0]<=a[t-1][2]&&a[t-1][1]<=a[t-1][2],"bag dominates");prefixes++}different+=+(a.at(-1)[0]!==a.at(-1)[2]);fixtures++}
A(fixtures===1024&&different>0,"support");
const names=["LAST","COUNT8","NOVEL","REVERSE","BAG","JOINT","LAG","GAP"],sizes=[2,18,18,18,18,162,18,18];
const x=rows.slice(1).map((r,i)=>+(r.c>rows[i].c)),f=flow(x);
let cases=[];for(let t=73;t<rows.length-1;t++){let s=x[t-1],z=f[t-1],k=[s,9*s+sum(x.slice(t-8,t)),9*s+z[0],9*s+z[1],9*s+z[2],81*s+9*z[0]+z[2],9*s+f[t-2][0],9*s+z[2]-z[0]];A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet");cases.push({k,y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
const selected=[0,1,2,4,5,7], modes=["FIX","ONLINE","DELAY"];
function predictAndUpdate(train,test,j,mode){
 const s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0)),n=[0,0];function add(x){a[x.y][x.k[j]]++;n[x.y]++}
 train.forEach(add);let p=[],updates=0;
 for(let t=0;t<test.length;t++){if(mode==="DELAY"&&t>=2){add(test[t-2]);updates++}
 let k=test[t].k[j],u=(a[0][k]+4/s)/(n[0]+4),v=(a[1][k]+4/s)/(n[1]+4);p.push(v/(u+v));
 if(mode==="ONLINE"){add(test[t]);updates++}}
 return {p,d:p.map(v=>+(v>.5)),updates};
}
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261229+lo),all=[];
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j of selected)for(let mode of modes){let a=predictAndUpdate(tr,te,j,mode);A(a.p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");A(a.updates===(mode==="FIX"?0:mode==="ONLINE"?te.length:te.length-2),"update count");all.push({...a,name:names[j]+"-"+mode})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}let m=j%3,base=j-m;return {name:a.name,ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,updates:a.updates,vsLAST:compare(m),vsCOUNT:compare(3+m),vsFIX:compare(base),vsDELAY:compare(base+2)}});out.push({lo,hi,n:y.length,train:tr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return{fixtures,prefixes,different,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));