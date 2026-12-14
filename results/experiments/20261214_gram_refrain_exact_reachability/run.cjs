'use strict';
const assert=require('node:assert/strict');
function maxima(w) {
  const N=w.length+1;
  let S=new Set([0]),peak=1;
  for(let i=0;i<w.length;i++){
    const T=new Set();
    for(const z of S){
      const r=z%N,m=Math.floor(z/N);
      // 0 is known agreement, 1 known disagreement, 2 unknown.
      if(w[i]!==1)T.add(m*N);
      if(w[i]!==0)T.add(Math.max(m,r+1)*N+r+1);
    }
    S=T;peak=Math.max(peak,S.size);
    for(const z of S)assert(z%N<=Math.floor(z/N)&&Math.floor(z/N)<=i+1);
    assert(S.size<=(i+2)*(i+3)/2);
  }
  return {values:[...new Set([...S].map(z=>Math.floor(z/N)))].sort((a,b)=>a-b),peak};
}
function enumMax(w){
  const U=w.flatMap((x,i)=>x===2?[i]:[]);
  const S=new Set();
  for(let b=0;b<2**U.length;b++){
    const W=w.slice();U.forEach((v,j)=>W[v]=(b>>j)&1);
    let r=0,m=0;
    for(const v of W){r=v?r+1:0;m=Math.max(r,m);}
    S.add(m);
  }
  return [...S].sort((a,b)=>a-b);
}
let n=0, prefix=0, p8=0, holes=0;
for(let j=0;j<3**8;j++){
 const w=[];for(let i=0,q=j;i<8;i++){w.push(q%3);q=Math.floor(q/3);}
 for(let k=0;k<=8;k++){
   const a=w.slice(0,k), f=maxima(a), v=f.values;assert.deepEqual(v,enumMax(a));++prefix;
   if(k===8){++n;p8=Math.max(p8,f.peak);holes+=v.length!==v.at(-1)-v[0]+1;}
 }
}
const long={};for(const k of [36,72,144]){
 const patterns={all_unknown:Array(k).fill(2),all_disagree:Array(k).fill(1),all_agree:Array(k).fill(0),partitions:Array.from({length:k},(_,i)=>i%7===0?0:i%7===6?1:2)};
 long[k]={};for(const [key,w] of Object.entries(patterns)){
   const r=maxima(w);long[k][key]={peak:r.peak,n_out:r.values.length,min:r.values[0],max:r.values.at(-1)};
 }
}
console.log(JSON.stringify({n,prefix,p8,holes,long}));
