function run(raw){
function check(x,msg){if(!x)throw Error(msg)}
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;check(hash.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {ts:Date.parse(a[0].replace(" ","T")),c:Number(a[4]),h:Number(a[2]),l:Number(a[3])}});check(rows.length===3653,"n");check(rows[0].ts===Date.UTC(2012,0,1)&&rows.at(-1).ts===Date.UTC(2021,11,31),"dates");check(rows.every((r,i)=>r.c>0&&Number.isFinite(r.c)&&(!i||r.ts-rows[i-1].ts===86400000)),"grid");
check(rows.every(r=>r.l>0&&r.l<=r.c&&r.c<=r.h&&Number.isFinite(r.h)),"OHLC");
function component(r,t){let a=(Math.log(r[t].h)+Math.log(r[t].l))/2,b=(Math.log(r[t-1].h)+Math.log(r[t-1].l))/2,da=a-b,dz=(Math.log(r[t].c)-a)-(Math.log(r[t-1].c)-b);check(Math.abs(Math.log(r[t].c/r[t-1].c)-da-dz)<1e-12,"identity");return [da,dz]}
function anchor(r){return (Math.log(r.h)+Math.log(r.l))/2}
function feat(r,t){let [a,z]=component(r,t),l=+(r[t].c>r[t-1].c),as=+(a>1e-12),zs=+(z>1e-12),geom=+(Math.log(r[t].c)-anchor(r[t])>1e-12);return [l,l*4+as*2+zs,(l*4+as*2+zs)*2+geom,geom]}
let x=[{c:10,h:11,l:9},{c:12,h:13,l:10},{c:11,h:12,l:10},{c:12,h:14,l:9}],test=feat(x,2);check(JSON.stringify(test)===JSON.stringify(feat(x.map(r=>({c:r.c*2,h:r.h*2,l:r.l*2})),2)),"scale");x[3].c=100;check(JSON.stringify(test)===JSON.stringify(feat(x,2)),"future");check(Math.log(11)>anchor(x[2]),"geom");
let data=[];for(let t=2;t<rows.length-1;t++){let y=+(rows[t+1].c>rows[t].c),a=+(component(rows,t+1)[0]>1e-12),b=+(anchor(rows[t+1])-Math.log(rows[t].c)>1e-12);data.push({d:rows[t+1].ts,y,a,b,f:feat(rows,t)})}
let out=[];
for(let year=2015;year<=2020;year++){let start=Date.UTC(year,0,1),stop=Date.UTC(year===2020?2022:year+1,0,1),tr=data.filter(r=>r.d<start),te=data.filter(r=>r.d>=start&&r.d<stop);check(tr.at(-1).d<te[0].d,"split");
function fit(field,j){let count=Array.from({length:16},()=>[0,0]),prior=tr.reduce((s,r)=>s+r[field],0)/tr.length;for(let r of tr){let a=count[r.f[j]];a[0]++;a[1]+=r[field]}return r=>{let [n,k]=count[r.f[j]];return +((n>=20?(k+1)/(n+2):prior)>prior)}}
let names=["GEOM","ANCHOR_LAST","ANCHOR_S","ANCHOR_GEOM","CLOSE_LAST","CLOSE_S"],fn=[r=>r.f[3],fit("a",0),fit("a",1),fit("a",2),fit("y",0),fit("y",1)],pred=fn.map(f=>te.map(f)),inds=te.map((_,i)=>i),state=20261227;
function met(q,indices,field){let n=[0,0],k=[0,0];for(let i of indices){let y=te[i][field];n[y]++;k[y]+=+(q[i]===y)}return {n:n[0]+n[1],labels:n,correct:k,ba:(k[0]/n[0]+k[1]/n[1])/2,acc:(k[0]+k[1])/(n[0]+n[1])}}
function rng(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
const samples=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let a=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((a+z)%te.length)}return ix});
let results=names.map((name,j)=>{let q=pred[j],field=j<4?"a":"y",scores=met(q,inds,field),bp=pred[j<4?0:4],d=q.map((v,i)=>+(v===te[i][field])-+(bp[i]===te[i][field])),ds=samples.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[te[i][field]]++;k[te[i][field]]+=d[i]}return (k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);return {name,field,scores,diagnostic_B:j<4?met(q,inds,"b"):null,delta:scores.ba-met(bp,inds,field).ba,lower:ds[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:q.filter((v,i)=>v!==bp[i]).length}});
out.push({year,train:tr.length,test:te.length,target_AB_agreement:te.filter(r=>r.a===r.b).length/te.length,results})}
return {fixtures:"PASS",data_fnv1a64:hash.toString(16),windows:out};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
