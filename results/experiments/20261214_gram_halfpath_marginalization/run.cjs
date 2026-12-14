'use strict';
const assert=require('node:assert/strict');
const S=[[-1,-1,[-1,2]],[-1,1,[-1,-1]],[1,-1,[1,-2]],[1,1,[1,1]]];
const lab=S.map(([u,v,p])=>{const z=p[0]+p[1]>0;assert.equal(z,u*v>0);return z;});
let max=0,affine={};
for(let b=-3;b<=3;b++)for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++){
 const gain=S.reduce((n,[u,v],idx)=>n+Number((b+x*u+y*v>0)===lab[idx]),0);
 if(gain>max){max=gain;affine={b,x,y};}
}
assert.equal(max,3);
let maxerr=0,n=0;
for(const [u,v] of S)for(const e1 of [-.25,-.125,0,.125,.25])for(const e2 of [-.25,-.125,0,.125,.25]){
 const a=u+e1,b=v+e2;
 const mass=S.map(([x,y])=>Math.exp(x*a+y*b));
 const p=mass.reduce((sum,z,i)=>sum+(lab[i]?z:0),0)/mass.reduce((s,z)=>s+z,0);
 const pd=Math.cosh(a+b)/(Math.cosh(a+b)+Math.cosh(a-b));
 maxerr=Math.max(maxerr,Math.abs(pd-p));assert(Math.abs(pd-p)<1e-12);
 assert.equal(p>.5,u*v>0);assert.equal(a*b>0,u*v>0);n++;
}
console.log(JSON.stringify({affine_max:max,affine,perturbed_cases:n,correct_mixture:n,correct_interaction:n,max_abs_cosh_difference:maxerr}));
