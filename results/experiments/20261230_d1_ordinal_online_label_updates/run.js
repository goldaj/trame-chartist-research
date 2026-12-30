function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=["LAST","COUNT8","PARITY","MID","MONO","COUPLE","JOINT","PARITY-ROT","PARITY-REV","PARITY-LAG7"],sizes=[2,18,8,8,8,8,32,8,8,8];
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);function bucket(a,b){A(Number.isSafeInteger(3*a)&&Number.isSafeInteger(2*b)&&a>=0&&a<=b,"safe ratio");return b===0?3:3*a<b?0:3*a>2*b?2:1}
function sg3(a){return 1+Math.sign(a)}
function compare(a,b){return a<b?0:a>b?2:1}
function shape(v){
let p=0,m=0,o=0,c=0,n=0;
for(let i=2;i<v.length;i++){
 let a=v[i-2],b=v[i-1],z=v[i];let ab=Math.sign(b-a),az=Math.sign(z-a),bz=Math.sign(z-b),q=ab*az*bz;
 if(!q)continue;n++;p+=q;m+=ab===-bz?ab:0;o+=ab===bz?ab:0;c+=q*Math.sign(z);
}
return n?[sg3(p),sg3(m),sg3(o),sg3(c)]:[3,3,3,3];
}
let fixtures=0;for(let i=0;i<78125;i++){
 let z=i,v=Array.from({length:7},()=>{let x=z%5-2;z=Math.floor(z/5);return x});
 let a=shape(v),b=shape(v.slice().reverse()),c=shape(v.map(x=>3*x+4));A(eq(a.slice(0,3),c.slice(0,3)),"affine ordinal");A(b[0]===(a[0]===3?3:2-a[0])&&b[1]===a[1]&&b[2]===(a[2]===3?3:2-a[2]),"time");
 let tri=[];for(let k=2;k<v.length;k++){let x=v.slice(k-2,k+1);if(new Set(x).size===3){
 let inv=0;for(let u=0;u<3;u++)for(let w=u+1;w<3;w++)inv+=+(x[u]>x[w]);let p=inv%2?-1:1;
 tri.push([p,x[1]===Math.max(...x)?1:x[1]===Math.min(...x)?-1:0, x[0]<x[1]&&x[1]<x[2]?1:x[0]>x[1]&&x[1]>x[2]?-1:0,p*Math.sign(x[2])])
 }}
 A(eq(a,tri.length?[0,1,2,3].map(k=>sg3(sum(tri.map(x=>x[k])))):[3,3,3,3]),"independent inversions");fixtures++;
}
const ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(rs[i].c>rs[i-1].c),n=v.filter(x=>x>0).length,a=shape(v),b=shape(v.slice(1).concat(v[0])),c=shape(v.slice().reverse()),d=shape(Array.from({length:8},(_,j)=>ret(rs,i-14+j)));return [s,9*s+n,4*s+a[0],4*s+a[1],4*s+a[2],4*s+a[3],16*s+4*a[0]+a[1],4*s+b[0],4*s+c[0],4*s+d[0]]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
function support(j,k,c){return c.c[0][k]>=5&&c.c[1][k]>=5}
let ta=names.map((_,j)=>te.map(z=>j<2||support(j,z.v[j],fitters[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
A(eq(ta[2],ta[8]),"parity reversal equivalent");let results=names.map((name,j)=>{if(j<2)return{name,ba:score(ta[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(ta[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,restricted=0,covered=0,coveredDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=support(j,k,fitters[j]),dual=ok&&support(j,k,cf[j]);covered+=ok?c[0]+c[1]:0;coveredDual+=dual?c[0]+c[1]:0;restricted+=dual?best:c[2]}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name,ba:score(ta[j]),absoluteLower:boots.map(w=>ta[j].reduce((a,v,i)=>a+w[i]*+(v===y[i]),0)).sort((a,b)=>a-b)[50],vsLAST:cmp(ta[j],ta[0]),vsCOUNT:cmp(ta[j],ta[1]),vsPARITY:cmp(ta[j],ta[2]),vsMID:cmp(ta[j],ta[3]),vsMONO:cmp(ta[j],ta[4]),vsCOUPLE:cmp(ta[j],ta[5]),vsROT:cmp(ta[j],ta[7]),vsREV:cmp(ta[j],ta[8]),vsLAG:cmp(ta[j],ta[9]),covered,coveredDual,cells:cells.size,oracle,restricted,unseen:te.filter(z=>fitters[j].c[0][z.v[j]]+fitters[j].c[1][z.v[j]]===0).length,codeDiffPARITY:te.filter(z=>z.v[j]!==z.v[2]).length}});
let dyn=[];let all=tr.concat(cal,te),hist=tr.length+cal.length;
const selected=[0,1,2,6],modes=["FROZEN-TC","EXPAND","ROLL180","DELAY7"];
function route(arr,mode,nout){
 const size=selected.map(j=>sizes[j]),p=selected.map(()=>[]),support=selected.map(()=>[]);
 let begin=0,end=0,n0=[0,0],c=selected.map(j=>Array.from({length:2},()=>Array(sizes[j]).fill(0)));
 function add(k,d){let z=arr[k];n0[z.y]+=d;for(let j=0;j<selected.length;j++)c[j][z.y][z.v[selected[j]]]+=d}
 for(let i=0;i<nout;i++){
  let newEnd=mode==="FROZEN-TC"?hist:hist+i-(mode==="DELAY7"?6:0);
  let newBegin=mode==="ROLL180"||mode==="DELAY7"?Math.max(0,newEnd-180):0;
  A(newEnd<=hist+i&&newBegin<=newEnd&&begin<=newBegin&&end<=newEnd,"causal cutoff");
  while(end<newEnd)add(end++,1);while(begin<newBegin)add(begin++,-1);
  A(sum(n0)===end-begin&&c.every(t=>t.every((q,k)=>sum(q)===n0[k])),"histogram");
  const x=arr[hist+i],pred=[];
  for(let j=0;j<selected.length;j++){
    let k=x.v[selected[j]],a=c[j][0][k],b=c[j][1][k],ok=j<2||Math.min(a,b)>=5;
    let v=+((b+4/size[j])/(n0[1]+4)>(a+4/size[j])/(n0[0]+4));
    pred.push(ok?v:pred[0]);p[j].push(pred[j]);support[j].push(ok);
  }
  A(pred.every(v=>v===0||v===1),"binary");
 }return {p,support}
}
let rout=modes.map(m=>route(all,m,n));let labelChecks=0;
for(let g=0;g<modes.length;g++){
 let m=modes[g],z=rout[g];
 for(let k of [1,37,99,Math.floor(n/2),n]){
  let crop=route(all.slice(0,hist+k),m,k);
  let altered=all.map((x,i)=>i>=hist+k-1?{...x,y:1-x.y}:x);
  let perturb=route(altered,m,k);
  A(eq(crop.p,z.p.map(v=>v.slice(0,k)))&&eq(crop.support,z.support.map(v=>v.slice(0,k))),"prefix route");
  A(eq(perturb,crop),"current/future label perturbation");
  labelChecks++;
 }
 for(let j=0;j<selected.length;j++){
  const p=z.p[j],t0=ta[selected[j]],frozen=rout[0].p[j];
  dyn.push({name:names[selected[j]],mode:m,ba:score(p),absoluteLower:boots.map(w=>p.reduce((a,v,i)=>a+w[i]*+(v===y[i]),0)).sort((a,b)=>a-b)[50],covered:z.support[j].filter(Boolean).length,vsLAST:cmp(p,ta[0]),vsCOUNT:cmp(p,ta[1]),vsParent:cmp(p,t0),vsFrozen:cmp(p,frozen),vsOnlineLAST:cmp(p,z.p[0])});
 }
}
windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,results,dyn,labelChecks})}return{fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
