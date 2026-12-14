'use strict';
const assert=require('node:assert/strict');
const S=[-1,0,1],p=[[0,1],[0,2],[1,2]], q=[-1,1,-1], lag=[-1,-1,1];
const sig=x=>x>0?1:x<0?-1:0;
const signs=w=>w.flat().map(sig);const ord=(w)=>w.map(row=>p.map(([i,j])=>sig(row[i]-row[j])));
const first=z=>z[0].toString()!==z[1].toString()?2:z[1].toString()!==z[2].toString()?3:0;
let N=0, syncSignDiff=0,asyncOrdDiff=0,asyncPairDiff=0,asyncUnaffectedPairDiff=0,gained=0,lost=0,changed=0,totalTransitions=0;
for(let j=0;j<3**9;j++){
 let n=j;const w=Array.from({length:3},()=>Array.from({length:3},()=>{const x=S[n%3];n=Math.floor(n/3);return x;}));
 const v=w.map((r,t)=>r.map(x=>x-q[t]));
 const a=w.map((r,t)=>r.map((x,i)=>x-(i===0?lag[t]:q[t])));
 const ori=ord(w),newf=ord(v),late=ord(a);
 assert.deepEqual(ori,newf);
 assert.deepEqual(ori.map(x=>x[2]),late.map(x=>x[2]));
 N++;
 syncSignDiff+=signs(w).toString()!==signs(v).toString();
 asyncOrdDiff+=ori.toString()!==late.toString();
 asyncPairDiff+=ori.flat().reduce((s,c,i)=>s+(c!==late.flat()[i]),0);
 const b=first(ori),l=first(late);
 totalTransitions+=!!b;
 if(!b&&l)gained++;
 if(b&&!l)lost++;
 if(b&&l&&b!==l)changed++;
}
console.log(JSON.stringify({N,syncSignDiff,asyncOrdDiff,asyncPairDiff,totalTransitions,gained,lost,changed}));
