const assert=require('node:assert/strict');
const state=(z,previous)=>z>=2?1:z<=-2?-1:previous;
function run(x,h,ds){
 const trace=[];
 for(const a of ds){x+=a;h=state(x,h);trace.push([x,h]);}
 return trace;
}
const groups={};const examples=[];
let checks=0;
for(let n=2;n<=6;n++){
 const k=Math.floor(n/2);
 const all=[];
 for(let x=-2;x<=2;x++)for(const st of [-1,1]){
  if(state(x,st)!==st)continue;
  for(let i=0;i<3**n;i++){
   const ds=Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3-1);
   const p=run(x,st,ds);
   const changed=ds.map((a,j)=>j<k?a:-a);
   assert.deepEqual(p.slice(0,k),run(x,st,changed).slice(0,k));
   checks++;
   const [fin,truth]=p[n-1],mid=p[k-1][0];
   all.push({x,st,ds,mid,fin,truth});
  }
 }
 const M=[new Map(),new Map()];
 const keys=r=>[JSON.stringify([r.x,r.st,r.fin]),JSON.stringify([r.x,r.st,r.mid,r.fin])];
 for(const a of all)keys(a).forEach((key,j)=>{
  if(!M[j].has(key))M[j].set(key,new Set());
  M[j].get(key).add(a.truth);
 });
 const metric={n:all.length,stale_errors:0,endpoint_reset_errors:0,end_certified:0,mid_certified:0,mid_additions:0,mid_errors:0};
 for(const r of all){
  const [cand,fine]=keys(r).map((z,j)=>M[j].get(z));
  assert(fine.has(r.truth));assert(cand.has(r.truth));
  assert([...fine].every(z=>cand.has(z)));
  metric.stale_errors+=Number(r.st!==r.truth);metric.endpoint_reset_errors+=Number(state(r.fin,r.st)!==r.truth);
  if(cand.size===1){assert(fine.size===1);metric.end_certified++;}
  if(fine.size===1){metric.mid_certified++;if(cand.size>1)metric.mid_additions++;}
  metric.mid_errors+=Number(fine.size===1&&!fine.has(r.truth));
  if(n===4&&cand.size>1&&fine.size===1&&examples.length<1)examples.push(r);
 }
 groups[n]=metric;
}
const total=Object.values(groups).reduce((a,r)=>{for(const [k,v] of Object.entries(r))a[k]=(a[k]||0)+v;return a;},{});
console.log(JSON.stringify({checks,total,groups,examples},null,2));
