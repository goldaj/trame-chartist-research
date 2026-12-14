'use strict';
const assert=require('node:assert/strict');
function run(bits){let n=0,m=0;for(const b of bits){m=b?m+1:0;n=Math.max(n,m);}return n;}
function bounds(w){
 const low=[],high=[];
 for(let i=0;i<4;i++){const e=w[i]===2||w[i+4]===2;const d=+(w[i]!==w[i+4]);low.push(e?0:d);high.push(e?1:d);}
 return [run(low),run(high),high.reduce((u,d,j)=>u+(d!==low[j]),0)];
}
const strata={},fixtures={certain:null,uncertain:null,holey:null};
let words=0, completions=0,holes=0;
for(let j=0;j<3**8;j++){
 let q=j,w=[];
 for(let i=0;i<8;i++){w.push(q%3);q=Math.floor(q/3);}
 const U=w.flatMap((v,i)=>v===2?[i]:[]);
 const observed=new Set();
 for(let mask=0;mask<2**U.length;mask++){
   const x=w.slice();U.forEach((v,j)=>x[v]=(mask>>j)&1);
   observed.add(run(x.slice(0,4).map((v,i)=>v!==x[i+4])));
   ++completions;
 }
 const [l,h,a]=bounds(w);
 assert.equal(l,Math.min(...observed));assert.equal(h,Math.max(...observed));
 const k=U.length+'|'+a, S=(strata[k]??={n:0,certain:0,holes:0});
 ++S.n;++words;
 if(l===h){
   ++S.certain;if(U.length&&fixtures.certain===null)fixtures.certain={w,l,h};
 } else if(U.length&&fixtures.uncertain===null)fixtures.uncertain={w,l,h};
 if(observed.size!==h-l+1){++S.holes;++holes;if(fixtures.holey===null)fixtures.holey={w,l,h,observed:[...observed].sort((a,b)=>a-b)};}
}
console.log(JSON.stringify({words,completions,holes,strata,fixtures}));
