'use strict';
const assert=require('node:assert/strict');
function parse(x) {
 const out=[]; let start=0,s=0,threshold=2;
 for(let i=0;i<x.length;i++){
   s+=x[i];
   if(Math.abs(s)>=threshold||i-start===2){
     out.push([start,i,Math.sign(s)]);
     threshold=s<0?3:2; start=i+1;s=0;
   }
 }
 return out;
}
const stats={streams:0,tokens:0,delay:[0,0,0],fixed_boundary_diff:0,realized_earlier_than_fixed_wait:0,prefix_checks:0};
for(let w=0;w<32;w++){
 const x=Array.from({length:5},(_,i)=>(w>>i)&1?1:-1);
 for(let d=0;d<243;d++){
   const arrivals=x.map((_,i)=>i+Math.floor(d/3**i)%3);
   let i=0,start=0,s=0,threshold=2;
   const emitted=[]; stats.streams++;
   for(let now=0;now<7;now++){
     while(i<x.length && arrivals[i]<=now){
       s+=x[i];
       if(Math.abs(s)>=threshold||i-start===2){
         const exact=Math.max(...arrivals.slice(0,i+1));
         assert.equal(exact,now); assert.ok(now<=i+2);
         emitted.push([start,i,Math.sign(s)]);
         stats.tokens++; stats.delay[now-i]++;
         if(now<i+2)stats.realized_earlier_than_fixed_wait++;
         threshold=s<0?3:2;start=i+1;s=0;
       } i++;
     }
     let n=arrivals.findIndex(a=>a>now); if(n<0)n=5;
     assert.deepEqual(emitted,parse(x.slice(0,n)));
     stats.prefix_checks++;
   }
   let j=0,v=0;const fixed=[];
   for(let k=0;k<5;k++){v+=x[k];if(Math.abs(v)>=2||k-j===2){fixed.push(k);j=k+1;v=0;}}
   if(JSON.stringify(fixed)!==JSON.stringify(emitted.map(t=>t[1])))stats.fixed_boundary_diff++;
 }
}
console.log(JSON.stringify(stats,null,2));
