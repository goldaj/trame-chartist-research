function run(raw){
function check(x,msg){if(!x)throw Error(msg)}
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;check(hash.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {ts:Date.parse(a[0].replace(" ","T")),c:Number(a[4])}});check(rows.length===3653,"n");check(rows[0].ts===Date.UTC(2012,0,1)&&rows.at(-1).ts===Date.UTC(2021,11,31),"dates");check(rows.every((r,i)=>r.c>0&&Number.isFinite(r.c)&&(!i||r.ts-rows[i-1].ts===86400000)),"grid");
function shape(c,t){let v=[];for(let j=t-7;j<=t;j++)v.push(Math.log(c[j]/c[j-1]));let n=Math.sqrt(v.reduce((a,b)=>a+b*b,0));return n>0?v.map(x=>x/n):v}
function closest(x,z,y,k=64){return z.map(b=>{let ds=x.map((a,i)=>{let d=0;for(let j=0;j<a.length;j++)d+=(a[j]-b[j])**2;return [d,i]});ds.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let w=0;for(let i=0;i<k;i++)w+=y[ds[i][1]];return (w+1)/(k+2)})}
let fixture=Array.from({length:15},(_,i)=>1+i*i),f=shape(fixture,8);check(f.every((v,i)=>Math.abs(v-shape(fixture.map(a=>2*a),8)[i])<1e-12),"scale");fixture[9]=200000;check(JSON.stringify(f)===JSON.stringify(shape(fixture,8)),"future");check(closest([[0,0],[0,0]],[[0,0]],[1,0],1)[0]===2/3,"tie")
const c=rows.map(r=>r.c),data=[];for(let t=8;t<c.length-1;t++){let d=rows[t+1].ts;data.push({d,y:+(c[t+1]>c[t]),last:+(c[t]>c[t-1]),v:shape(c,t)})}
let out=[];
for(let year=2015;year<=2020;year++){let start=Date.UTC(year,0,1),stop=Date.UTC(year===2020?2022:year+1,0,1),tr=data.filter(r=>r.d<start),te=data.filter(r=>r.d>=start&&r.d<stop);check(tr.at(-1).d<te[0].d,"split");let prior=tr.reduce((s,r)=>s+r.y,0)/tr.length,n=[0,0],k=[0,0],tx=tr.map(r=>r.v),ex=te.map(r=>r.v),y=tr.map(r=>r.y);for(let r of tr){n[r.last]++;k[r.last]+=r.y}
let last=te.map(r=>n[r.last]>=20?(k[r.last]+1)/(n[r.last]+2):prior),p=[last,closest(tx,ex,y),closest(tx.map(v=>v.map(Math.abs)),ex.map(v=>v.map(Math.abs)),y),closest(tx.map(v=>v.slice().sort((a,b)=>a-b)),ex.map(v=>v.slice().sort((a,b)=>a-b)),y),closest(tx.map(v=>v.slice().reverse()),ex,y)],same=last.slice();
for(let b of [0,1]){let t=tr.filter(r=>r.last===b),e=te.map((r,i)=>[r,i]).filter(([r])=>r.last===b);if(t.length>=64){let z=closest(t.map(r=>r.v),e.map(([r])=>r.v),t.map(r=>r.y));e.forEach(([_r,i],j)=>same[i]=z[j])}}p.push(same);
let names=["LAST","SHAPE","MAG","BAG","REVERSE","SAME"],pred=p.map(q=>q.map(v=>+(v>prior))),inds=te.map((_,i)=>i),state=20261227;
function met(q,indices){let n=[0,0],k=[0,0],brier=0;for(let i of indices){let y=te[i].y;n[y]++;k[y]+=+(+(q[i]>prior)===y);brier+=(q[i]-y)**2}return {n:n[0]+n[1],labels:n,correct:k,ba:(k[0]/n[0]+k[1]/n[1])/2,acc:(k[0]+k[1])/(n[0]+n[1]),brier:brier/indices.length}}
function rng(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
const samples=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let a=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((a+z)%te.length)}return ix});
let results=names.map((name,j)=>{let q=pred[j],scores=met(p[j],inds),vs={};for(let bi of [0,1]){let bp=pred[bi],d=q.map((v,i)=>+(v===te[i].y)-+(bp[i]===te[i].y)),ds=samples.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[te[i].y]++;k[te[i].y]+=d[i]}return (k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);vs[names[bi]]={delta:scores.ba-met(p[bi],inds).ba,lower:ds[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:q.filter((v,i)=>v!==bp[i]).length}}return {name,scores,vs}});
out.push({year,train:tr.length,test:te.length,results})}
return {fixtures:"PASS",data_fnv1a64:hash.toString(16),windows:out};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
