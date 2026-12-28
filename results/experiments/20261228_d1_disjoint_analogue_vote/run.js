function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}







function pop(x){return (x&1)+((x>>1)&1)+((x>>2)&1)+((x>>3)&1)}
function vote(a,fall){let q=sum(a.map(v=>2*v-1));return q===0?fall:+(q>0)}
function emit(v){let w=v&15,l=w&1,d=[],y=[];for(let j=1;j<=4;j++){d.push(pop(w^((v>>(4*j))&15)));y.push((v>>(4*j-1))&1)}let mn=Math.min(...d),mx=Math.max(...d),abs=d.map(x=>Math.min(x,4-x)),am=Math.min(...abs),signed=y.flatMap((b,i)=>abs[i]!==am||d[i]===2?[]:[d[i]>2?1-b:b]);return [l,y[0],vote(y,l),vote(y.filter((_,i)=>d[i]===mn),l),vote(y.filter((_,i)=>d[i]===mx),l),vote(signed,l)]}
function brute(v){let a=Array.from({length:20},(_,i)=>(v>>(19-i))&1),w=a.slice(16),l=a[19],z=[0,4,8,12].map(i=>[a.slice(i,i+4).filter((x,j)=>x!==w[j]).length,a[i+4]]),d=z.map(x=>x[0]),mi=Math.min(...d),ma=Math.max(...d),m=Math.min(...d.map(x=>x>2?4-x:x));function v2(list){let up=list.filter(x=>x===1).length;return 2*up===list.length?l:+(2*up>list.length)}return [l,a[16],v2(z.map(x=>x[1])),v2(z.filter(x=>x[0]===mi).map(x=>x[1])),v2(z.filter(x=>x[0]===ma).map(x=>x[1])),v2(z.filter(x=>x[0]!==2&&Math.min(x[0],4-x[0])===m).map(x=>x[0]>2?1-x[1]:x[1]))]}
let fixtures=0,closeDiff=0,signedDiff=0,farDiff=0;for(let v=0;v<(1<<20);v++){let a=emit(v),b=emit(v^((1<<20)-1)),c=brute(v);A(a.every((x,i)=>x===c[i]&&x===1-b[i]),"independent alignment/complement");if(a[3]!==a[2])closeDiff++;if(a[5]!==a[3])signedDiff++;if(a[3]!==a[4])farDiff++;fixtures++}
const cases=[];let v=0;for(let t=1;t<rows.length-1;t++){v=((v<<1)|+(rows[t].c>rows[t-1].c))&((1<<20)-1);if(t<20)continue;let p=emit(v),k=p.map((q,j)=>j===0?q:2*p[0]+q);cases.push({k,y:+(rows[t+1].c>rows[t].c),d:rows[t+1].d,p})}
const names=["LAST","FIRST","ALL","CLOSE","FAR","SIGNED"],sizes=[2,4,4,4,4,4];
function fit(xs,j){let f=[0,1].map(y=>{let a=Array(sizes[j]).fill(4/sizes[j]);for(let x of xs)if(x.y===y)a[x.k[j]]++;let n=sum(a);return a.map(v=>v/n)});return f[1].map((v,i)=>v/(v+f[0][i]))}

let out=[];for(let lo of [2015,2016,2017,2018,2019,2020]){let hi=lo===2020?2022:lo+1,tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1));let probs=names.map((_,j)=>{let p=fit(tr,j);return te.map(x=>p[x.k[j]])}),y=te.map(x=>x.y),ix=y.map((_,i)=>i),dec=probs.map(p=>p.map(v=>+(v>.5)));let r=rng(20261228+lo);
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(r()*y.length);for(let z=0;z<30&&ii.length<y.length;z++)ii.push((k+z)%y.length)}return ii});
let results=names.map((name,j)=>{let ok=dec[j].map((v,i)=>+(v===y[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(dec[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return {delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:dec[j].filter((v,i)=>v!==dec[b][i]).length}}return {name,train:tr.length,support:new Set(tr.map(x=>x.k[j])).size,ba:ba(ok,ix),raw:sum(ok)/ok.length,vsLAST:cmp(0),vsFIRST:cmp(1),vsALL:cmp(2),vsFAR:cmp(4),vsCLOSE:cmp(3)}});out.push({lo,hi,n:y.length,closeDiff:te.filter(x=>x.p[3]!==x.p[2]).length,signedDiff:te.filter(x=>x.p[5]!==x.p[3]).length,farDiff:te.filter(x=>x.p[4]!==x.p[3]).length,classes:[0,1].map(k=>y.filter(v=>v===k).length),results})}return {fixtures,closeDiff,signedDiff,farDiff,windows:out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
