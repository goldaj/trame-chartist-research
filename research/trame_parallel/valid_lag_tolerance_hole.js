function sweep(){
 const D=[-2,-1,0,1,2],counts={cases:5**7,previousCanShare:0,loss:0,noCommonWithOverlap:0,onlyDifferentCentres:0,narrowHole:0,latestLeft:0};
 let example={};
 for(let a=0;a<5**7;a++){
  let b=a;const w=Array.from({length:7},()=>{const v=D[b%5];b=Math.floor(b/5);return v}),v=w.slice(0,3),x=w[3],y=w[4],p=w[5],q=w[6];
  const hit=(v,u)=>Math.abs(v-u)<=1;
  if(!v.some(v=>hit(v,x)&&hit(v,y)))continue;
  counts.previousCanShare++;
  const A=v.filter(v=>hit(v,p)),B=v.filter(v=>hit(v,q)); const joint=v.some(v=>hit(v,p)&&hit(v,q));
  if(!A.length||!B.length||joint)continue;
  counts.loss++;
  if(p!==q)counts.onlyDifferentCentres++;
  const lo=Math.max(p-1,q-1),hi=Math.min(p+1,q+1);
  if(lo<=hi){
   counts.noCommonWithOverlap++;
   if(lo===hi)counts.narrowHole++;
   if(A.includes(v[2])||B.includes(v[2]))counts.latestLeft++;
   example.hole??={v,p,q,lo,hi};
  }
 }
 return {counts,example};
}
console.log(JSON.stringify(sweep(),null,2));