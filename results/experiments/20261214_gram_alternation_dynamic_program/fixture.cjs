'use strict';
const assert=require('node:assert/strict');
function add(M,k,v){if(!M.has(k)||v<M.get(k))M.set(k,v);}
function solve(A,B){
 const n=A.length,m=B.length;
 const T=Array.from({length:n+1},()=>Array.from({length:m+1},()=>new Map()));
 T[0][0].set(-1,-Infinity);
 let levels=0,visited=0;
 for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){
    const q=T[i][j];visited+=q.size;levels=Math.max(levels,q.size);
    for(const [key,last] of q){
       const gap=key<0?0:Math.floor(key/2),side=key<0?-1:key%2;
       for(const [idx,k,L,N] of [[i,0,A,T[i+1]?.[j]],[j,1,B,T[i][j+1]]]){
          if(idx>=L.length)continue;
          const [a,b]=L[idx],time=Math.max(last,a);
          if(time<=b)add(N,2*(gap+Number(side>=0&&side!==k))+k,time);
       }
    }
 }
 const expires=new Set([...T[n][m].keys()].map(i=>i<0?0:Math.floor(i/2)));
 return {counts:[...expires].sort((a,b)=>a-b),visited,max_cell:levels};
}
function brute(A,B){
 const s=new Set;
 function f(i,j,side,time,k){
   if(i===A.length&&j===B.length){s.add(k);return;}
   if(i<A.length){const [a,b]=A[i],c=Math.max(a,time);if(c<=b)f(i+1,j,0,c,k+Number(side===1));}
   if(j<B.length){const [a,b]=B[j],c=Math.max(a,time);if(c<=b)f(i,j+1,1,c,k+Number(side===0));}
 }
 f(0,0,-1,-Infinity,0);
 return [...s].sort((a,b)=>a-b);
}
let nseed=20261214;
function r(n){nseed=(Math.imul(nseed,1664525)+1013904223)>>>0;return Math.floor(n*nseed/2**32);}
const state={old_panel:0,mixed_panel:0,mixed_impossible:0,mixed_holes:0};
const starts=[];
for(let a=0;a<6;a++)for(let b=a;b<6;b++)for(let c=b;c<6;c++)starts.push([a,b,c].map(t=>[t,t+2]));
for(const a of starts)for(const b of starts){
 assert.deepEqual(solve(a,b).counts,brute(a,b)); state.old_panel++;
}
for(let s=0;s<384;s++){
 const a=Array.from({length:1+r(6)},()=>{const t=r(12)-3;return[t,t+r(7)];});
 const b=Array.from({length:1+r(6)},()=>{const t=r(12)-3;return[t,t+r(7)];});
 const got=solve(a,b).counts;assert.deepEqual(got,brute(a,b));
 state.mixed_panel++;state.mixed_impossible+=Number(!got.length);
 if(got.length)state.mixed_holes+=Number(got.length<got.at(-1)-got[0]+1);
}
assert.deepEqual(solve([[2,2],[0,0]],[[1,1]]).counts,[]);
assert.deepEqual(solve([[0,2],[0,2],[1,3]],[[3,5],[3,5],[4,6]]).counts,[1,3]);
assert.deepEqual(solve([[0,0]],[[2,2]]).counts,[1]);
const a=Array.from({length:64},(_,i)=>[i*3,i*3+9]);
const b=Array.from({length:64},(_,i)=>[i*3+1,i*3+8]);
const t=Date.now(); let stress=solve(a,b);
state.stress={...stress,ms:Date.now()-t};
console.log(JSON.stringify(state,null,2));
