function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}









const rank=a=>a.map(x=>a.filter(y=>y<x).length),sgn=Math.sign;
function area(x,y){return sum(x.map((v,i)=>v*y[(i+1)%x.length]-x[(i+1)%x.length]*y[i]))}
function triangles(x,y){let v=0;for(let i=1;i<x.length-1;i++)v+=(x[i]-x[0])*(y[i+1]-y[0])-(x[i+1]-x[0])*(y[i]-y[0]);return v}
function assoc(x,y){let s=0;for(let i=0;i<x.length;i++)for(let j=i+1;j<x.length;j++)s+=sgn(x[j]-x[i])*sgn(y[j]-y[i]);return sgn(s)}
function emit(a,b){let x=rank(a),y=rank(b),v=area(x,y),s=assoc(x,y);return [s+1,sgn(v)+1,v===0?0:Math.abs(v)<8?1:2,v]}
function key(a,b,c,d,l){let [s,v,m]=emit(a,b),[,w]=emit(c,d),co=sum(a.slice(1).map((x,i)=>+(x>a[i])));return [l,5*l+co,3*l+s,3*l+v,3*l+m,9*l+3*s+v,3*l+w]}
const names=["LAST","COUNT-LAST","ASSOC","AREA","ABS-AREA","ASSOC-AREA","AREA-LAG"],sizes=[2,10,6,6,6,18,6];
let fixtures=0,nonzero=0,areaMax=0,joint=new Set;
for(let v=0;v<59049;v++){let x=v,q=[];for(let i=0;i<10;i++){q.push(x%3);x=Math.floor(x/3)}let a=q.slice(0,5),b=q.slice(5),[s,z,m,h]=emit(a,b),u=rank(a),w=rank(b);A(h===triangles(u,w),"triangles");A(emit(a.slice(1).concat(a[0]),b.slice(1).concat(b[0]))[3]===h,"rotation");let rev=emit(a.slice().reverse(),b.slice().reverse());A(rev[0]===s&&rev[3]===-h,"reversal");A(emit(b,a)[3]===-h,"swap");A(JSON.stringify(emit(a.map(x=>x*x+2),b.map(x=>3*x+7)))===JSON.stringify([s,z,m,h]),"monotone");joint.add(3*s+z);nonzero+=h!==0;areaMax=Math.max(areaMax,Math.abs(h));fixtures++}
A([0,1,2].some(s=>joint.has(3*s)&&joint.has(3*s+2)),"not alias");
const cases=[];for(let t=5;t<rows.length-1;t++){let a=rows.slice(t-4,t+1),b=rows.slice(t-5,t);cases.push({k:key(a.map(x=>x.c),a.map(x=>x.v),b.map(x=>x.c),b.map(x=>x.v),+(rows[t].c>rows[t-1].c)),y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d})}
A(cases.every(c=>c.k.every((k,j)=>k>=0&&k<sizes[j])),"alphabet");
let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),ix=y.map((_,i)=>i),r=rng(20261228+lo),all=[];function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
for(let j=0;j<names.length;j++){let s=sizes[j],a=Array.from({length:2},()=>Array(s).fill(0));for(let x of tr)a[x.y][x.k[j]]++;let p=te.map(x=>{let k=x.k[j],u=(a[0][k]+4/s)/(sum(a[0])+4),v=(a[1][k]+4/s)/(sum(a[1])+4);return v/(u+v)});A(p.every(x=>Number.isFinite(x)&&x>0&&x<1),"prob");all.push({d:p.map(x=>+(x>.5)),p,trainSupport:a[0].filter((x,k)=>x+a[1][k]>0).length,unseen:te.filter(x=>a[0][x.k[j]]+a[1][x.k[j]]===0).length})}
let results=all.map((a,j)=>{const ok=a.d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b].d[i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:a.d.filter((v,i)=>v!==all[b].d[i]).length}}return {name:names[j],ba:ba(ok,ix),nll:-sum(a.p.map((p,i)=>Math.log(y[i]?p:1-p)))/y.length,trainSupport:a.trainSupport,unseen:a.unseen,vsLAST:compare(0),vsCOUNT:compare(1),vsASSOC:compare(2),vsLAG:compare(6)}});out.push({lo,hi,n:y.length,train:tr.length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}
return{fixtures,distinctAssocArea:[...joint].sort(),areaMax,nonzero,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
