"use strict";
const A=[-2,-1,0,1,2];
function summarise(a){
 let p=0,lo=0,hi=0,prev=0,run=0,best=0;
 for(const x of a){p+=x;lo=Math.min(lo,p);hi=Math.max(hi,p);const v=Math.sign(x);run=v?(v===prev?run+1:1):0;prev=v;best=Math.max(best,run);}
 return {ohlc:[0,hi,lo,p].join(","),best};
}
function swap(a,i){const b=[...a];[b[i],b[i+1]]=[b[i+1],b[i]];return b;}
function key(a){return [...a].sort((a,b)=>a-b).join(",");}
let cases=0,immobile=0,rejected=0,accepted=0,changed=0,invariantBroken=0;
for(let n=0;n<5**6;n++){
 let q=n;const s=[];for(let i=0;i<6;i++){s.push(A[q%5]);q=Math.floor(q/5);}
 const p=summarise(s);
 for(let i=0;i<5;i++){
   cases++;
   if(s[i]===s[i+1]){immobile++;continue;}
   const b=swap(s,i),r=summarise(b);
   if(p.ohlc!==r.ohlc){rejected++;continue;}
   accepted++;
   if(p.best!==r.best)changed++;
   const back=swap(b,i);
   if(back.some((x,k)=>x!==s[k])||summarise(back).ohlc!==r.ohlc||key(s)!==key(b))invariantBroken++;
 }
}
console.log(JSON.stringify({cases,immobile,rejected,accepted,changed,invariantBroken}));
if(invariantBroken||cases!==78125||cases!==immobile+rejected+accepted||!changed)process.exitCode=1;
