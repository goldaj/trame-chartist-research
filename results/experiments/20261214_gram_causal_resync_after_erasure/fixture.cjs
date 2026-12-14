'use strict';
const assert=require('node:assert/strict');
function parse(x,start=0){
 let q=[start,0,2], out=[];
 for(let i=start;i<x.length;i++){
   q[1]+=x[i];
   if(Math.abs(q[1])>=q[2]||i-q[0]===2){
     out.push([q[0],i,Math.sign(q[1])].join(':'));
     q=[i+1,0,q[1]<0?3:2];
   }
 }
 return {q:q.join(':'),out};
}
const stats={};
for(const gap of [1,2]){
 const d=stats[gap]={streams:0,rejoined:0,advanced:0,new_tokens:0,naive_tokens:0,naive_wrong:0,causal_tokens:0,rejoined_ambiguous:0};
 for(let a=0;a+gap<=10;a++)for(let w=0;w<1024;w++){
   d.streams++;
   const x=Array.from({length:10},(_,i)=>(w>>i)&1?1:-1);
   const comp=Array.from({length:2**gap},(_,m)=>x.map((v,i)=>i>=a&&i<a+gap?((m>>(i-a))&1?1:-1):v));
   const full=comp.map(z=>parse(z));
   const common=full[0].out.filter((t,i)=>full.every(f=>f.out.slice(0,i+1).join()===full[0].out.slice(0,i+1).join()));
   const truth=parse(x).out; let rejoin=-1;
   for(let j=a+gap;j<=10;j++){
      const qs=comp.map(z=>parse(z.slice(0,j)).q);
      if(qs.every(q=>q===qs[0])){rejoin=j;break;}
   }
   if(rejoin!==-1){
      d.rejoined++;
      if(full.some(f=>f.out.join()!==full[0].out.join()))d.rejoined_ambiguous++;
      const eligible=t=>{const [s,e]=t.split(':').map(Number);return s>=a+gap&&e>=rejoin;};
      const found=full[0].out.filter(eligible);
      assert.deepEqual(found,truth.filter(eligible));
      assert.ok(full.every(f=>JSON.stringify(f.out.filter(eligible))===JSON.stringify(found)));
      d.causal_tokens+=found.length;
      const added=found.filter(t=>!common.includes(t)).length;
      d.advanced+=Number(added>0);d.new_tokens+=added;
   }
   const naive=parse(x,a+gap).out;
   d.naive_tokens+=naive.length;d.naive_wrong+=naive.filter(t=>!truth.includes(t)).length;
 }
}
console.log(JSON.stringify(stats,null,2));
