const V=[-2,-1,1,2], sg=Math.sign;
function lanes(w){return [0,1,2].map(j=>w.filter((_,i)=>i%3===j));}
function state(A){
 const sums=A.map(a=>a.reduce((s,v)=>s+v,0));
 const m=A.map(a=>a.reduce((s,v,i)=>s+i*v,0));
 const sign=sg((m[0]-m[1])*(m[1]-m[2])*(m[2]-m[0]));
 return{sums,m,sign};
}
function parse(w){
 for(const f of [6,9]){
  if(f>w.length)break;
  const A=lanes(w.slice(0,f)),x=state(A);if(x.sums[0]&&x.sums.every(s=>s===x.sums[0]))return{f,A,x};
 }
 return null;
}
const stats={n:0,emit:0,early:0,nonzero:0,vsSortedDiff:0,vsSortedOpp:0,sortedNonzero:0,
 cyclicPhaseDiff:0,reversalDiff:0,internalReverseDiffSigned:0,sumAlias:0},fixtures={};
function run(w){
 if(w.length<9){for(const x of V)run([...w,x]);return;}
 stats.n++;const q=parse(w);if(!q)return;
 const {A,x,f}=q, r=state(lanes(w.slice(0,f).reverse())), cycle=state([A[1],A[2],A[0]]),
  ri=state(A.map(a=>[...a].reverse())),s=state(A.map(a=>[...a].sort((a,b)=>a-b)));
 stats.emit++;stats.early+=+(f===6);stats.nonzero+=+(x.sign!==0);stats.cyclicPhaseDiff+=+(cycle.sign!==x.sign);
 stats.reversalDiff+=+(r.sign!==x.sign);stats.internalReverseDiffSigned+=+(ri.sign!==-x.sign);
 stats.vsSortedDiff+=+(x.sign!==s.sign);stats.vsSortedOpp+=+(x.sign*s.sign<0);stats.sortedNonzero+=+(s.sign!==0);
 stats.sumAlias+=+(sg(x.sums[0])===sg(x.sums.reduce((a,b)=>a+b,0)));
 if(x.sign*ri.sign<0)fixtures.inventoryOpposite??={w:w.slice(0,f),phases:A,token:x,witness:ri};
 if(JSON.stringify(q)!==JSON.stringify(parse(w.slice(0,f))))throw Error('prefix');
}
run([]);
if(stats.cyclicPhaseDiff||stats.reversalDiff||stats.internalReverseDiffSigned||stats.sumAlias!==stats.emit)throw Error('identity');
console.log(JSON.stringify({stats,fixtures},null,2));