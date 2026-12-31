function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100),v:Number(a[5])}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&Number.isFinite(r.v)&&r.v>=0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
const names=["LAST","COUNT8","BARRIER-EXCESS","BARRIER-EXCESS-PERM","BARRIER-EXCESS-FIXED","BARRIER-LAST","BARRIER-LAST-PERM","BARRIER-LAST-FIXED","BARRIER-SURVIVORS","BARRIER-SURVIVORS-PERM","BARRIER-SURVIVORS-FIXED"],sizes=[2,18,...Array(9).fill(10)];
function top(a,x){return +(2*a.filter(y=>y<x).length>=a.length)}
function cb(x){return x<=-3?0:x<0?1:x===0?2:x<3?3:4}
function barrierReduction(a,b){
 let q=a.map((x,j)=>x-b[j]),parts=[],z=0;
 for(let x of q){if(x===0){parts.push(z);z=0}else z+=x}
 parts.push(z);
 let alive=parts.filter(x=>x!==0),res=sum(alive.map(Math.abs)),mass=sum(q),gap=(res-Math.abs(mass))/2;
 A(Number.isInteger(gap)&&gap>=0&&gap<=4&&alive.length<=4,"barrier mass");return[gap,alive.at(-1)||0,alive.length]
}
function rb(j,x){return j===1?cb(x):x}

const perm=v=>[v[0],v[2],v[3],v[1],v[4],v[5],v[6],v[7]];
function fixed(a,b){
 let ids=[0,1,2,3].filter(i=>a[i]!==b[i]),u=a.slice(),v=b.slice();for(let j=0;j<ids.length;j++){let i=ids[j],k=ids[(j+1)%ids.length];u[i]=a[k];v[i]=b[k]}return[u,v]
}
let fixtures=0,dist=[0,0,0],changed=0;
for(let mask=0;mask<6561;mask++){let t=mask,q=[];for(let i=0;i<8;i++){q.push(t%3-1);t=Math.floor(t/3)}let a=q.map(x=>+(x===1)),b=q.map(x=>+(x===-1)),[u,v]=fixed(a,b),p=barrierReduction(a,b),z=barrierReduction(u,v);A(sum(a)===sum(u)&&sum(b)===sum(v)&&eq(a.slice(4),u.slice(4))&&eq(b.slice(4),v.slice(4))&&a.every((x,i)=>(x===b[i])===(u[i]===v[i])),"matched support");for(let j=0;j<3;j++)dist[j]+=rb(j,p[j])!==rb(j,z[j]);changed+=+(!eq(a,u));fixtures++}
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(v[7]>0),n=sum(v.map(x=>+(x>0))),a=Array.from({length:8},(_,j)=>{let k=i-7+j;return top(Array.from({length:16},(_,t)=>ret(rs,k-16+t)),v[j])}),b=Array.from({length:8},(_,j)=>{let k=i-7+j;return top(rs.slice(k-16,k).map(z=>z.v),rs[k].v)}),p=barrierReduction(a,b),z=barrierReduction(perm(a),perm(b)),f=barrierReduction(...fixed(a,b));return [s,9*s+n,...p.flatMap((x,k)=>[5*s+rb(k,x),5*s+rb(k,z[k]),5*s+rb(k,f[k])])]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
const supported=(f,k)=>Math.min(f.c[0][k],f.c[1][k])>=5;

// Compare real grammar and geometry-matched controls under identical causal feedback.
const js=[0,1,2,4,5,7,8,10];
function online(past,te,j,limit){
 let queue=past.slice(limit?Math.max(0,past.length-limit):0),n=[0,0],c=[Array(sizes[j]).fill(0),Array(sizes[j]).fill(0)],b=[0,0],base=[[0,0],[0,0]];
 function inc(z,d){n[z.y]+=d;c[z.y][z.v[j]]+=d;b[z.y]+=d;base[z.y][z.v[0]]+=d}
 for(let z of queue)inc(z,1);
 let pred=[],support=0,updates=0;
 const choose=(C,N,k,K)=>+((C[1][k]+4/K)/(N[1]+4)>(C[0][k]+4/K)/(N[0]+4));
 for(let z of te){
   A(queue.at(-1).d<z.d,"future in training");
   const k=z.v[j],ok=j<2||Math.min(c[0][k],c[1][k])>=5;
   pred.push(ok?choose(c,n,k,sizes[j]):choose(base,b,z.v[0],2));support+=ok;
   // Exactly one observed label appended after that origin was scored.
   inc(z,1);queue.push(z);updates++;
   if(limit&&queue.length>limit){inc(queue.shift(),-1)}
   A(sum(n)===queue.length&&c.every((a,y)=>sum(a)===n[y]),"counts");
 }
 return {pred,support,updates};
}
let windows=[];
for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1);
 const tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let fitters=names.map((_,j)=>fit(tr,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
 let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
 function lower(dd){return boots.map(w=>dd.reduce((s,v,i)=>s+w[i]*v,0)).sort((a,b)=>a-b)[50]}
 function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);return{delta:ba(dd),lower:lower(dd),repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
 const frozen=js.map(j=>te.map(z=>j<2||supported(fitters[j],z.v[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
 const past=[...tr,...cal];
 let on=[0,365].map(L=>js.map(j=>online(past,te,j,L)));
 let ext=[0,365].map(L=>{let base=L?past.slice(-L):past,fs=names.map((_,j)=>fit(base,j));return js.map(j=>te.map(z=>j<2||supported(fs[j],z.v[j])?fs[j].v[z.v[j]]:fs[0].v[z.v[0]]))});
 let result=js.map((j,k)=>({name:names[j],ba:score(frozen[k])}));
 for(let i=0;i<2;i++)for(let k=0;k<js.length;k++){
   let x=on[i][k],p=x.pred;A(ext[i][k][0]===p[0],"same initial state");
   // First prediction must be identical if the current label is changed; and truncation does not alter prefix.
   let alt={...te[0],y:1-te[0].y};A(online(past,[alt],js[k],i?365:0).pred[0]===p[0],"label leakage");
   let pre=online(past,te.slice(0,37),js[k],i?365:0);A(eq(pre.pred,p.slice(0,37)),"prequential prefix");
   result.push({name:names[js[k]]+(i?"-ROLL365":"-EXPAND"),ba:score(p),absoluteLower:lower(p.map((v,i)=>+(v===y[i]))),support:x.support,updates:x.updates,vsFrozen:cmp(p,frozen[k]),vsSameInit:cmp(p,ext[i][k]),vsLAST:cmp(p,frozen[0]),vsCOUNT:cmp(p,frozen[1]),vsOnlineLAST:cmp(p,on[i][0].pred),vsOnlineCOUNT:cmp(p,on[i][1].pred),vsMatchedOnline:k>=2?cmp(p,on[i][k%2===0?k+1:k-1].pred):null});
 }
 for(let i=0;i<2;i++)for(let k=0;k<js.length;k++){let p=ext[i][k];result.push({name:names[js[k]]+(i?"-ROLL365-FROZEN":"-EXTENDED-FROZEN"),ba:score(p),absoluteLower:lower(p.map((v,k)=>(+(v===y[k])))),vsFrozen:cmp(p,frozen[k]),vsLAST:cmp(p,ext[i][0]),vsCOUNT:cmp(p,ext[i][1])})}
 windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,result});
}
return {fixtures,dist,changed,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
