const set=[-1,0,1];
const space=set.flatMap(a=>set.flatMap(b=>set.map(c=>[a,b,c])));
function sign(w,dedup=true){
 let a=0,b=0;const ids=new Set();
 for(const [id,n] of w){
  if(dedup&&ids.has(id))continue;
  ids.add(id);a+=+(n===1);b+=+(n===-1);
 }
 if(a>=2&&b>=2)throw Error("inconclusive");
 return a>=2?1:b>=2?-1:0;
}
const encode=v=>v.map((q,id)=>[id,q]);
function first(seq,test){
 for(let i=0;i<seq.length;i++){
  const z=test(seq[i]);
  if(z!==0)return [i,z];
 }
 return [-1,0];
}
function same(a,b){return a[0]===b[0]&&a[1]===b[1]}
const normal=v=>sign(encode(v)),binary=v=>sign(encode(v.map(q=>q||-1)));
let counts={paths:0,prefix:0,premature:0,fabricated:0,sign_change_when_both:0,same:0,duplicated_false_quorum:0};
for(const a of space){
 const flips=encode(a).reverse().map(([i,q])=>[(i+1)%3,q]);
 if(sign(flips)!==normal(a))throw Error("identity");
 for(const [i,q] of encode(a)){
  if(!q)continue;
  const w=[...encode(a),[i,q]];
  if(sign(w)!==normal(a))throw Error("duplicate changed result");
  if(!normal(a)&&sign(w,false)!==0)counts.duplicated_false_quorum++;
 }
 for(const b of space)for(const c of space){
  const w=[a,b,c],x=first(w,normal),y=first(w,binary);
  for(let i=0;i<4;i++){
   const ref=x[0]>=0&&x[0]<i?x:[-1,0];
   if(!same(first(w.slice(0,i),normal),ref))throw Error("past changed");
   counts.prefix++;
  }
  counts.paths++;
  counts.same+=+same(x,y);
  counts.premature+=+(x[0]>=0&&y[0]>=0&&y[0]<x[0]);
  counts.fabricated+=+(x[0]<0&&y[0]>=0);
  counts.sign_change_when_both+=+(x[1]&&y[1]&&x[1]!==y[1]);
 }
}
console.log(JSON.stringify(counts,null,2));
