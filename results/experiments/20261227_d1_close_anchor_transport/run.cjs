function run(raw){
function check(x,msg){if(!x)throw Error(msg)}
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;check(hash.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {ts:Date.parse(a[0].replace(" ","T")),c:Number(a[4]),h:Number(a[2]),l:Number(a[3])}});check(rows.length===3653,"n");check(rows[0].ts===Date.UTC(2012,0,1)&&rows.at(-1).ts===Date.UTC(2021,11,31),"dates");check(rows.every((r,i)=>r.c>0&&Number.isFinite(r.c)&&(!i||r.ts-rows[i-1].ts===86400000)),"grid");
check(rows.every(r=>r.l>0&&r.l<=r.c&&r.c<=r.h&&Number.isFinite(r.h)),"OHLC");
function component(r,t){let a=(Math.log(r[t].h)+Math.log(r[t].l))/2,b=(Math.log(r[t-1].h)+Math.log(r[t-1].l))/2,da=a-b,dz=(Math.log(r[t].c)-a)-(Math.log(r[t-1].c)-b);check(Math.abs(Math.log(r[t].c/r[t-1].c)-da-dz)<1e-12,"identity");return [da,dz]}
function features(r,t){let [a,z]=component(r,t),[pa,pz]=component(r,t-1),last=+(r[t].c>r[t-1].c),as=+(a>1e-12),zs=+(z>1e-12),cross=2*last+as,dom=+(Math.abs(z)>Math.abs(a)),lag=+(Math.abs(pz)>Math.abs(pa));return [last,as,zs,cross,2*cross+dom,2*cross+lag]}
let x=[{c:10,h:11,l:9},{c:12,h:13,l:10},{c:11,h:12,l:10},{c:12,h:14,l:9}],f=features(x,2);check(JSON.stringify(f)===JSON.stringify(features(x.map(r=>({c:r.c*2,h:r.h*2,l:r.l*2})),2)),"scale");x[3].c=100;check(JSON.stringify(f)===JSON.stringify(features(x,2)),"future");
const data=[];for(let t=2;t<rows.length-1;t++){let f=features(rows,t);data.push({d:rows[t+1].ts,y:+(rows[t+1].c>rows[t].c),ay:+(component(rows,t+1)[0]>1e-12),dom:f[4]%2,f})}
let cut=Date.UTC(2020,0,1),tr=data.filter(r=>r.d<cut),te=data.filter(r=>r.d>=cut);check(te.length===731,"monitor");const prior=tr.reduce((s,r)=>s+r.y,0)/tr.length;
let names=["LAST","ANCHOR","RESID","CROSS","DOM","LAG"],maps=names.map((_,j)=>{let cells=new Map();for(let r of tr){let k=r.f[j],a=cells.get(k)||[0,0];a[0]++;a[1]+=r.y;cells.set(k,a)}return cells});
let fallback=names.map(()=>0),pred=names.map((_,j)=>te.map(r=>{let a=maps[j].get(r.f[j]);if(!a||a[0]<20){fallback[j]++;a=maps[0].get(r.f[0])}return +((a&&a[0]>=20?(a[1]+1)/(a[0]+2):prior)>prior)}));
function met(p,indices,field="y"){let n=[0,0],k=[0,0];for(let i of indices){let y=te[i][field];n[y]++;k[y]+=+(p[i]===y)}return {n:n[0]+n[1],labels:n,correct:k,ba:(k[0]/n[0]+k[1]/n[1])/2,acc:(k[0]+k[1])/(n[0]+n[1])}}
let inds=te.map((_,i)=>i),y20=inds.filter(i=>te[i].d<Date.UTC(2021,0,1)),y21=inds.filter(i=>te[i].d>=Date.UTC(2021,0,1)),state=20261227;
function rng(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
const samples=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let a=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((a+z)%te.length)}return ix});
let results=names.map((name,j)=>{let p=pred[j],scores=met(p,inds),vs={};for(let bi of [0]){let bp=pred[bi],d=p.map((v,i)=>+(v===te[i].y)-+(bp[i]===te[i].y)),ds=samples.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[te[i].y]++;k[te[i].y]+=d[i]}return (k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);vs[names[bi]]={delta:scores.ba-met(bp,inds).ba,lower:ds[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==bp[i]).length}}return {name,scores,anchor_target_diagnostic:met(p,inds,"ay"),years:[met(p,y20),met(p,y21)],vs,cells_supported:[...maps[j].values()].filter(a=>a[0]>=20).length,fallback:fallback[j]}});
return {fixtures:"PASS",train:tr.length,monitor:te.length,first_train:new Date(tr[0].d).toISOString(),data_fnv1a64:hash.toString(16),target_agreement:te.filter(r=>r.y===r.ay).length/te.length,dominance_by_label:[0,1].map(d=>[0,1].map(y=>te.filter(r=>r.dom===d&&r.y===y).length)),results};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
