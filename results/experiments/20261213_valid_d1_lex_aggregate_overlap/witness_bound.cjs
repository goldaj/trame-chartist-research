// node witness_bound.cjs <J+1 lex metrics.json> <multi-scale union metrics.json>
const fs=require("node:fs"),assert=require("node:assert/strict");
const read=i=>JSON.parse(fs.readFileSync(process.argv[i],"utf8"));
const s=read(2),u=read(3)[1];
const N=u.oracle_votes.class_count,weights=N.map(n=>.5/n);
assert.equal(N[0]+N[1],s.n);assert.equal(s.baseline,u.ba_twin);
const dot=(x)=>x[0]*weights[0]+x[1]*weights[1];
const eps=1e-10;
const state=[];
for(let a=0;a<=N[0];a++)for(let b=0;b<=N[1];b++)
 if(Math.abs(dot([a,b])-(1-s.baseline))<eps)state.push([a,b]);
assert.equal(state.length,1);const errors=state[0];
function compatible(m){
 const v=[];
 for(let repair0=0;repair0<=m.repair;repair0++)for(let harm0=0;harm0<=m.harm;harm0++){
  const r=[repair0,m.repair-repair0],h=[harm0,m.harm-harm0];
  if(r.some((x,i)=>x>errors[i])||h.some((x,i)=>x>N[i]-errors[i]))continue;
  if(Math.abs(dot(r.map((r,j)=>r-h[j]))-(m.ba-s.baseline))<eps)v.push({r,h});
 }
 return v;
}
const a=s.arms.common,b=s.arms.factor;
const A=compatible(a),B=compatible(b);
const overlap=b.repair+a.harm-b.repair_vs_common;
assert.equal(overlap,a.repair+b.harm-b.harm_vs_common);
function bounds(x,y,n){return [Math.max(0,x+y-n),Math.min(x,y)];}
let best=null,worst=null,num=0;
for(const a of A)for(const b of B){
 const [x0,x1,y0,y1]=[0,1,0,1].map((j,i)=>i<2?bounds(a.r[j],b.r[j],errors[j]):bounds(a.h[j],b.h[j],N[j]-errors[j]));
 for(let i=x0[0];i<=x0[1];i++)for(let j=x1[0];j<=x1[1];j++)for(let k=y0[0];k<=y0[1];k++){
   const l=overlap-i-j-k;if(l<y1[0]||l>y1[1])continue;
   const good=[a.r[0]+b.r[0]-i,a.r[1]+b.r[1]-j];
   const q={a,b,repair_overlap:[i,j],harm_overlap:[k,l],good,oracle:s.baseline+dot(good)};
   num++;
   if(!best||q.oracle>best.oracle)best=q;
   if(!worst||q.oracle<worst.oracle)worst=q;
 }
}
assert(num>0);
console.log(JSON.stringify({n:s.n,N,errors,baseline:s.baseline,common_margins:A.length,factor_margins:B.length,feasible:num,overlap,best,worst},null,2));