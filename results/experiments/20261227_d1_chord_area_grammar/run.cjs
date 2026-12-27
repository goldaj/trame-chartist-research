function run(raw){
function check(x,msg){if(!x)throw Error(msg)}
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;check(hash.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {ts:Date.parse(a[0].replace(" ","T")),c:Number(a[4])}});check(rows.length===3653,"n");check(rows[0].ts===Date.UTC(2012,0,1)&&rows.at(-1).ts===Date.UTC(2021,11,31),"dates");check(rows.every((r,i)=>r.c>0&&Number.isFinite(r.c)&&(!i||r.ts-rows[i-1].ts===86400000)),"grid");
const eps=1e-12;
function features(c,t){let r=[];for(let j=t-7;j<=t;j++)r.push(Math.log(c[j]/c[j-1]));let sum=r.reduce((a,b)=>a+b,0),last=+(c[t]>c[t-1]),end=last*2+(sum>eps?1:0),abs=r.map(Math.abs),total=abs.reduce((a,b)=>a+b,0);
function shape(z){let area=0,cs=0,prev=0,cross=0;for(let i=0;i<7;i++){cs+=z[i];let d=cs-sum*(i+1)/8;area+=d;let s=d>eps?1:d< -eps?-1:0;if(s){if(prev&&s!==prev)cross++;prev=s}}return [+(area>eps),Math.min(2,cross)]}
let [ar,cross]=shape(r),[rev]=shape(r.slice().reverse());return [last,end,end*2+ar,end*3+cross,end*2+(total>eps&&Math.max(...abs)/total>=1/3?1:0),end*2+rev];
}
let x=[1];for(let i=1;i<=8;i++)x.push(x.at(-1)*Math.exp(i/100));x.push(99);let f=features(x,8);check(f[2]!==f[5],"reverse");check(JSON.stringify(f)===JSON.stringify(features(x.map(a=>2*a),8)),"scale");x[9]=200;check(JSON.stringify(f)===JSON.stringify(features(x,8)),"future");
const c=rows.map(r=>r.c),data=[];for(let t=8;t<c.length-1;t++){data.push({d:rows[t+1].ts,y:+(c[t+1]>c[t]),f:features(c,t)})}
let cut=Date.UTC(2020,0,1),tr=data.filter(r=>r.d<cut),te=data.filter(r=>r.d>=cut);check(te.length===731,"monitor");const prior=tr.reduce((s,r)=>s+r.y,0)/tr.length;
let names=["LAST","END","AREA","CROSS","BAG","REVERSE"],maps=names.map((_,j)=>{let cells=new Map();for(let r of tr){let k=r.f[j],a=cells.get(k)||[0,0];a[0]++;a[1]+=r.y;cells.set(k,a)}return cells});
let fallback=names.map(()=>0),pred=names.map((_,j)=>te.map(r=>{let a=maps[j].get(r.f[j===5?2:j]);if(!a||a[0]<20){fallback[j]++;if(j>=2)a=maps[1].get(r.f[1]);if(!a||a[0]<20||j<2)a=maps[0].get(r.f[0])}return +((a&&a[0]>=20?(a[1]+1)/(a[0]+2):prior)>prior)}));
function met(p,indices){let n=[0,0],k=[0,0];for(let i of indices){let y=te[i].y;n[y]++;k[y]+=+(p[i]===y)}return {n:n[0]+n[1],labels:n,correct:k,ba:(k[0]/n[0]+k[1]/n[1])/2,acc:(k[0]+k[1])/(n[0]+n[1])}}
let inds=te.map((_,i)=>i),y20=inds.filter(i=>te[i].d<Date.UTC(2021,0,1)),y21=inds.filter(i=>te[i].d>=Date.UTC(2021,0,1)),state=20261227;
function rng(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
const samples=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let a=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((a+z)%te.length)}return ix});
let results=names.map((name,j)=>{let p=pred[j],scores=met(p,inds),vs={};for(let bi of [0,1]){let bp=pred[bi],d=p.map((v,i)=>+(v===te[i].y)-+(bp[i]===te[i].y)),ds=samples.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[te[i].y]++;k[te[i].y]+=d[i]}return (k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);vs[names[bi]]={delta:scores.ba-met(bp,inds).ba,lower:ds[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:p.filter((v,i)=>v!==bp[i]).length}}return {name,scores,years:[met(p,y20),met(p,y21)],vs,cells_supported:[...maps[j].values()].filter(a=>a[0]>=20).length,fallback:fallback[j]}});
return {fixtures:"PASS",train:tr.length,monitor:te.length,first_train:new Date(tr[0].d).toISOString(),data_fnv1a64:hash.toString(16),results};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
