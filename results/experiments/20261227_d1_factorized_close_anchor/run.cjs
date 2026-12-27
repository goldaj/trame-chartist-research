function run(raw){
function check(x,msg){if(!x)throw Error(msg)}
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;check(hash.toString(16)==="8bc16902c74ab2e0","hash");
let rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {ts:Date.parse(a[0].replace(" ","T")),c:Number(a[4]),h:Number(a[2]),l:Number(a[3])}});check(rows.length===3653,"n");check(rows[0].ts===Date.UTC(2012,0,1)&&rows.at(-1).ts===Date.UTC(2021,11,31),"dates");check(rows.every((r,i)=>r.c>0&&Number.isFinite(r.c)&&(!i||r.ts-rows[i-1].ts===86400000)),"grid");
check(rows.every(r=>r.l>0&&r.l<=r.c&&r.c<=r.h&&Number.isFinite(r.h)),"OHLC");
function component(r,t){let a=(Math.log(r[t].h)+Math.log(r[t].l))/2,b=(Math.log(r[t-1].h)+Math.log(r[t-1].l))/2,da=a-b,dz=(Math.log(r[t].c)-a)-(Math.log(r[t-1].c)-b);check(Math.abs(Math.log(r[t].c/r[t-1].c)-da-dz)<1e-12,"identity");return [da,dz]}
function f(r,t){let [a,z]=component(r,t),l=+(r[t].c>r[t-1].c),as=+(a>1e-12),zs=+(z>1e-12),dom=+(Math.abs(z)>Math.abs(a));return [l,l*4+as*2+zs,as*2+zs,l*2+dom]}
function xorProb(a,d){return a*(1-d)+(1-a)*d}check(xorProb(1,1)===0&&xorProb(1,0)===1&&xorProb(0,1)===1,"xor");
let x=[{c:10,h:11,l:9},{c:12,h:13,l:10},{c:11,h:12,l:10},{c:12,h:14,l:9}],test=f(x,2);check(JSON.stringify(test)===JSON.stringify(f(x.map(r=>({c:r.c*2,h:r.h*2,l:r.l*2})),2)),"scale");x[3].c=100;check(JSON.stringify(test)===JSON.stringify(f(x,2)),"future");
let data=[];for(let t=2;t<rows.length-1;t++){let y=+(rows[t+1].c>rows[t].c),a=+(component(rows,t+1)[0]>1e-12);data.push({d:rows[t+1].ts,y,a,diff:y^a,f:f(rows,t)})}
let cut=Date.UTC(2020,0,1),tr=data.filter(r=>r.d<cut),te=data.filter(r=>r.d>=cut);check(te.length===731,"monitor");
function fit(field,j){let count=Array.from({length:8},()=>[0,0]),prior=tr.reduce((s,r)=>s+r[field],0)/tr.length;for(let r of tr){let a=count[r.f[j]];a[0]++;a[1]+=r[field]}return {prior,p:r=>{let [n,k]=count[r.f[j]];return n>=20?(k+1)/(n+2):prior}}}
let last=fit("y",0),direct=fit("y",1),aS=fit("a",1),dS=fit("diff",1),aSplit=fit("a",2),dSplit=fit("diff",3),prior=direct.prior;
let joint=Array.from({length:8},()=>[0,0,0,0]);for(let r of tr)joint[r.f[1]][2*r.a+r.diff]++;
function jp(r){let q=joint[r.f[1]],n=q.reduce((a,b)=>a+b,0);return n>=20?(q[1]+.5+q[2]+.5)/(n+2):prior}
let names=["LAST","DIRECT","JOINT","FACTOR","SPLIT","BLEND"],p=names.map(()=>[]),aux={aS:[],dS:[],aSplit:[],dSplit:[]},gap=0;
for(let r of te){let v=direct.p(r),j=jp(r);check(v===j,"joint marginal");let a=aS.p(r),d=dS.p(r),aa=aSplit.p(r),dd=dSplit.p(r),z=xorProb(a,d),s=xorProb(aa,dd);[last.p(r),v,j,z,s,(v+s)/2].forEach((x,i)=>p[i].push(x));aux.aS.push(a);aux.dS.push(d);aux.aSplit.push(aa);aux.dSplit.push(dd);gap+=Math.abs(j-z)}
let pred=p.map(q=>q.map(v=>+(v>prior))),inds=te.map((_,i)=>i),y20=inds.filter(i=>te[i].d<Date.UTC(2021,0,1)),y21=inds.filter(i=>te[i].d>=Date.UTC(2021,0,1)),state=20261227;
function met(q,indices,field="y",threshold=prior){let n=[0,0],k=[0,0],brier=0;for(let i of indices){let y=te[i][field];n[y]++;k[y]+=+(+(q[i]>threshold)===y);brier+=(q[i]-y)**2}return {n:n[0]+n[1],labels:n,correct:k,ba:(k[0]/n[0]+k[1]/n[1])/2,acc:(k[0]+k[1])/(n[0]+n[1]),brier:brier/indices.length}}
function rng(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
const samples=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let a=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((a+z)%te.length)}return ix});
let results=names.map((name,j)=>{let q=pred[j],scores=met(p[j],inds),vs={};for(let bi of [0,1]){let bp=pred[bi],d=q.map((v,i)=>+(v===te[i].y)-+(bp[i]===te[i].y)),ds=samples.map(ix=>{let n=[0,0],k=[0,0];for(let i of ix){n[te[i].y]++;k[te[i].y]+=d[i]}return (k[0]/n[0]+k[1]/n[1])/2}).sort((a,b)=>a-b);vs[names[bi]]={delta:scores.ba-met(p[bi],inds).ba,lower:ds[49],repairs:d.filter(v=>v===1).length,harms:d.filter(v=>v===-1).length,flips:q.filter((v,i)=>v!==bp[i]).length}}return {name,scores,years:[met(p[j],y20),met(p[j],y21)],vs}});
return {fixtures:"PASS",train:tr.length,monitor:te.length,data_fnv1a64:hash.toString(16),joint_factor_mean_abs_difference:gap/te.length,auxiliary:{aS:met(aux.aS,inds,"a",aS.prior),dS:met(aux.dS,inds,"diff",dS.prior),aSplit:met(aux.aSplit,inds,"a",aSplit.prior),dSplit:met(aux.dSplit,inds,"diff",dSplit.prior)},results};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
