// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const cut=6,K=(arrival)=>arrival<=cut?2**(arrival-2):0;
const sg=(l,h)=>l>0?1:h<0?-1:0;
const extrema=w=>[Math.min(...w),Math.max(...w)];
const res={words:243,certified_independent:0,certified_ordered:0,certified_common:0,ordered_only_vs_independent:0,common_only_vs_ordered:0,exact_independent_assignments:0,ordered_assignments:0};
let orderExample=null,commonExample=null,cutExample=null;
for(let i=0;i<243;i++){
 let n=i;const w=Array.from({length:5},()=>{const v=n%3-1;n=Math.floor(n/3);return v;});
 const v=w.flatMap((x,k)=>x?[[x,k+2]]:[]);
 const all=[],ordered=[];
 function rec(j,p,z,ok){
  if(j===v.length){all.push(z);if(ok)ordered.push(z);return;}
  const [x,t]=v[j];for(let d=0;d<3;d++)rec(j+1,t+d,z+x*K(t+d),ok&&t+d>=p);
 }
 rec(0,0,0,true);res.exact_independent_assignments+=all.length;res.ordered_assignments+=ordered.length;
 const shared=[0,1,2].map(d=>v.reduce((s,[x,t])=>s+x*K(t+d),0));
 if(v.every(([,t])=>t+2<=6))assert(shared.every((s,j)=>s===2**j*shared[0]));
 let dp=new Map([[0,[0,0]]]);
 for(const [x,t] of v){
  const next=new Map();
  for(let d=0;d<3;d++){
   const j=t+d;let lo=Infinity,hi=-Infinity;
   for(const [p,[a,b]] of dp)if(p<=j){lo=Math.min(lo,a+x*K(j));hi=Math.max(hi,b+x*K(j));}
   if(lo!==Infinity)next.set(j,[lo,hi]);
  }
  dp=next;
 }
 const finite=[...dp.values()].flat(),A=extrema(all),B=extrema(ordered),C=extrema(shared);
 assert.deepEqual(extrema(finite),B);
 for(const [X,Y] of [[A,B],[B,C]])assert(X[0]<=Y[0]&&X[1]>=Y[1]);
 const a=sg(...A),b=sg(...B),c=sg(...C);
 res.certified_independent+=+!!a;res.certified_ordered+=+!!b;res.certified_common+=+!!c;
 if(b&&!a){res.ordered_only_vs_independent++;orderExample??={w,A,B,C};}
 if(c&&!b){res.common_only_vs_ordered++;commonExample??={w,A,B,C};}
 if(shared[0]&&shared[2]&&Math.sign(shared[0])!==Math.sign(shared[2]))cutExample??={w,shared};
}
console.log(JSON.stringify({counts:res,orderExample,commonExample,cutExample},null,2));