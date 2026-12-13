// Node, no dependencies. Run node enumerate.cjs path/to/quorum/metrics.json
const fs=require("node:fs"), assert=require("node:assert/strict");
const m=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const b=m.ba_cut, q=[1-b,...[1,2,3].map(k=>m.quorum[k].ba),b];
const delta=q.slice(0,4).map((x,i)=>x-q[i+1]);
const policies=Array.from({length:16},(_,mask)=>{
  const votes=[0,1,2,3].filter(k=>mask&(1<<k));
  return {votes,ba:b+votes.reduce((s,k)=>s+delta[k],0)};
});
for(let k=0;k<4;k++)assert(Math.abs(q[k]-policies[16-(1<<k)].ba)<1e-14);
console.log(JSON.stringify({n:m.n,cut:b,delta,policies,best:policies.reduce((u,v)=>u.ba>=v.ba?u:v)},null,2));