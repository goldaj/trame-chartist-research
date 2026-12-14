'use strict';
const assert=require('node:assert/strict');
function parse(x) {
 const out=[];let s=0,start=0,tr=2;
 x.forEach((v,i)=>{
   s+=v;
   if(Math.abs(s)>=tr||i-start===2){
     out.push([start,i,Math.sign(s)].join(':'));
     tr=s<0?3:2; start=i+1; s=0;
   }
 });
 return out;
}
function possibilities(x){
 const i=x.indexOf(null);
 if(i<0)return [parse(x)];
 return [-1,1].flatMap(v=>possibilities(x.map((a,j)=>j===i?v:a)));
}
const table={};
for(const gap of [1,2]){
 const d=table[gap]={streams:0,checks:0,strict:0,certified:0,imputed:0,false_imputed:0,later_certified:0,latent:0,ambiguous_despite_fixed_first_boundary:0};
 for(let a=0;a+gap<=7;a++)for(let w=0;w<128;w++){
   const x=Array.from({length:7},(_,i)=>(w>>i)&1?1:-1);
   const v=x.map((z,i)=>a<=i&&i<a+gap?null:z);
   const truth=parse(x);d.streams++;let old=[],fixedFirst=false;
   for(let j=1;j<=7;j++){
      const can=possibilities(v.slice(0,j));const common=[];
      for(let k=0;k<can[0].length&&can.every(t=>t[k]===can[0][k]);k++) common.push(can[0][k]);
      assert.deepEqual(old,common.slice(0,old.length));
      assert.deepEqual(common,truth.slice(0,common.length));
      old=common;d.checks++;
      if(j===7)fixedFirst=can.every(t=>t.length&&t[0].split(':')[1]===can[0][0]?.split(':')[1])&&!common.length;
   }
   const strict=parse(v.slice(0,a));
   const imp=parse(v.map(z=>z??1));
   d.strict+=strict.length;d.certified+=old.length;d.latent+=truth.length;
   d.later_certified+=Number(old.length>strict.length);
   d.imputed+=imp.length;d.false_imputed+=imp.filter((s,i)=>s!==truth[i]).length;
   d.ambiguous_despite_fixed_first_boundary+=Number(fixedFirst);
 }
}
console.log(JSON.stringify(table,null,2));
