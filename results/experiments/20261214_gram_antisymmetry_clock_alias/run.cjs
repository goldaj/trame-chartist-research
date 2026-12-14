'use strict';
const assert=require('node:assert/strict');
function diff(a,b){
  assert.equal(a.length,b.length);
  let u=0,v=0;
  for(let i=0;i<a.length-1;i++){u+=a[i]*b[i+1];v+=b[i]*a[i+1];}
  return (u-v)/(a.length-1);
}
let n=0,zeros=0,avg=0,lo=Infinity,hi=-Infinity;
const hist={};
for(let k=0;k<8192;k++){
 const x=Array.from({length:13},(_,i)=>(k>>i)&1?1:-1);
 const aa=x.slice(1), bb=x.slice(0,-1);
 const lag2=x.slice(0,11).reduce((s,z,i)=>s+z*x[i+2],0)/11;
 const d=diff(aa,bb);assert(Math.abs(d-(1-lag2))<1e-14);
 assert(Math.abs(diff(bb,aa)+d)<1e-14);assert.equal(diff(aa,aa),0);assert.equal(diff(bb,bb),0);
 const aRe=aa.slice(0,-1), bRe=bb.slice(1); assert.deepEqual(aRe,bRe);assert.equal(diff(aRe,bRe),0);
 n++;zeros+=d===0;avg+=d;lo=Math.min(lo,d);hi=Math.max(hi,d);
 const c=Math.round(d*11/2);hist[c]=(hist[c]??0)+1;
}
console.log(JSON.stringify({n,zeros,nonzero:n-zeros,avg:avg/n,minimum:lo,maximum:hi,hist}));
