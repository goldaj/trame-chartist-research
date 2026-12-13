// node bound.cjs <pinned quorum metrics.json> <pinned union metrics.json>
const fs=require("node:fs"),assert=require("node:assert/strict");
const read=j=>JSON.parse(fs.readFileSync(process.argv[j],"utf8"));
const m=read(2),u=read(3)[0];
assert(m.n===u.n&&m.ba_cut===u.ba_cut);
const {quorum:q}=m, a=Object.values(m.arms);
function tables(n,p,t,arms) {
 const out=[];
 for(let xy=0;xy<=p;xy++)for(let xz=0;xz<=p-xy;xz++){
  const yz=p-xy-xz,x=arms[0]-t-xy-xz,y=arms[1]-t-xy-yz,z=arms[2]-t-xz-yz;
  if(Math.min(x,y,z)>=0&&x+y+z===n)out.push([0,x,y,xy,z,xz,yz,t]);
 }
 return out;
}
const fixture=tables(0,1,1,[2,2,1]);
assert.deepEqual(fixture,[[0,0,0,1,0,0,0,1]]);
const spec=k=>[q[1][k]-q[2][k],q[2][k]-q[3][k],q[3][k],a.map(x=>x[k])];
const R=tables(...spec("repair")),H=tables(...spec("harm"));
assert(R.length&&H.length);
const counts=u.oracle_votes.class_count, wr=.5/Math.min(...counts),wh=.5/Math.max(...counts);
const b=m.ba_cut,empty=1-2*b-(q[1].ba-b);assert(empty<0);
function choices(i){return Array.from({length:7},(_,k)=>k+1).filter(k=>i&(1<<(k-1)));}
const weight=(tab,ix)=>ix.reduce((s,k)=>s+tab[k],0);
const all=Array.from({length:128},(_,i)=>{
 const use=choices(i),maxRepair=Math.max(...R.map(t=>weight(t,use))),minHarm=Math.min(...H.map(t=>weight(t,use)));
 return {use,maxRepair,minHarm,ba_at_most:b+wr*maxRepair-wh*minHarm};
});
const max=all.reduce((a,b)=>a.ba_at_most>=b.ba_at_most?a:b);
assert(all[127].maxRepair===q[1].repair&&all[127].minHarm===q[1].harm);
console.log(JSON.stringify({n:m.n,cut:b,class_counts:counts,loss_flip_without_votes:empty,feasible_repair_tables:R.length,feasible_harm_tables:H.length,bound:max,all},null,2));