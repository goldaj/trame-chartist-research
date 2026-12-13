// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");const seg=[];
for(let a=0;a<6;a++)for(let b=a+1;b<=6;b++)seg.push([a,b]);
const paths=Array.from({length:729},(_,i)=>{let n=i;return Array.from({length:6},()=>{const v=n%3-1;n=Math.floor(n/3);return v;});});
const s={interval_pairs:0,measurements:0,endpoint_only_understates:0,endpoint_only_matches:0,endpoint_only_overstates:0,independent_overstates:0,same_duration_distinct:0,same_duration_endpoint_understates:0,known_frozen_step_strictly_shrinks:0};
let example=null;
for(const A of seg)for(const B of seg){
 const mask=Array.from({length:6},(_,k)=>+(A[0]<=k&&k<A[1])-+(B[0]<=k&&k<B[1]));
 const radius=mask.reduce((s,x)=>s+Math.abs(x),0);
 const theta=radius-Math.abs(mask[2]);
 let l=Infinity,h=-Infinity,ll=Infinity,hh=-Infinity;
 for(const p of paths){
  const v=p.reduce((s,x,k)=>s+x*mask[k],0),v0=v-p[2]*mask[2];
  l=Math.min(l,v);h=Math.max(h,v);ll=Math.min(ll,v0);hh=Math.max(hh,v0);
  s.measurements+=2;
 }
 assert.deepEqual([l,h],[-radius||0,radius]);assert.deepEqual([ll,hh],[-theta||0,theta]);s.interval_pairs++;
 const d=Math.abs(A[1]-B[1]),w1=A[1]-A[0],w2=B[1]-B[0];
 s.endpoint_only_understates+=+(d<radius);s.endpoint_only_matches+=+(d===radius);s.endpoint_only_overstates+=+(d>radius);s.independent_overstates+=+(w1+w2>radius);
 s.known_frozen_step_strictly_shrinks+=+(theta<radius);
 if(w1===w2&&A[1]!==B[1]){
  const tau=Math.abs(A[0]-B[0]);
  assert.equal(radius,2*Math.min(tau,w1));s.same_duration_distinct++;s.same_duration_endpoint_understates+=+(d<radius);
  if(d<radius)example??={A,B,only_end:d,exact:radius,independent:w1+w2,overlap:w1-radius/2};
 }
}
console.log(JSON.stringify({counts:s,example},null,2));