'use strict';
const assert=require('node:assert/strict');
const D=[];
for(let a=1;a<8;a++)for(let b=1;a+b<8;b++)for(let c=1;a+b+c<8;c++)D.push([a,b,c,8-a-b-c]);
assert.equal(D.length,35);
const pulse=k=>k===0?1:0;const slow=k=>1/((k+1)*(k+2));
function spread(d,mode){
 return d.flatMap(n=>Array.from({length:n},(_,k)=>mode==='pulse'?pulse(k):mode==='slow'?slow(k):1/n));
}
let lo=Infinity,hi=-Infinity,min=null,max=null;
const distinct=new Set();
for(const d of D){
 const P=spread(d,'pulse'),S=spread(d,'slow'),F=spread(d,'future');
 assert.equal(P.reduce((x,v)=>x+v),4);
 assert(Math.abs(F.reduce((x,y)=>x+y)-4)<1e-14);
 d.forEach(n=>assert(Math.abs(Array.from({length:n},(_,k)=>slow(k)).reduce((x,y)=>x+y)-n/(n+1))<1e-14));
 const q=S.reduce((x,v)=>x+v);
 if(q<lo){lo=q;min=d;}
 if(q>hi){hi=q;max=d;}
 distinct.add(F[0]);
}
let checks=0,futureViolations=0,example=null;
for(const a of D)for(const b of D){
  const flags=d=>spread(d,'pulse');
  const A=flags(a),B=flags(b);const s=A.findIndex((v,j)=>v!==B[j]);const n=s===-1?8:s;
  for(const k of ['pulse','slow'])assert.deepEqual(spread(a,k).slice(0,n),spread(b,k).slice(0,n));
  if(spread(a,'future').slice(0,n).toString()!==spread(b,'future').slice(0,n).toString()){
   futureViolations++;if(example===null){const u=spread(a,'future'),v=spread(b,'future'),k=u.findIndex((x,j)=>j<n&&x!==v[j]);example={a,b,n,slot:k+1,weights:[u[k],v[k]]};}
  }
  checks++;
}
console.log(JSON.stringify({schedules:D.length,lo,hi,min,max,distinct_future_first:distinct.size,checks,futureViolations,example}));
