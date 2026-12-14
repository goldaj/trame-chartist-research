'use strict';
const assert=require('node:assert/strict');
const slots=[];
const limit=process.argv.includes('--wide')?6:3;
for(let a=0;a<limit;a++)for(let b=a;b<limit;b++)for(let c=b;c<limit;c++)slots.push([a,b,c]);
const words=[];
for(let k=0;k<64;k++){
 const w=Array.from({length:6},(_,i)=>(k>>i)&1);
 if(w.reduce((a,b)=>a+b)===3)words.push(w);
}
const xor=w=>w.slice(1).reduce((s,v,i)=>s+(v!==w[i]),0);
function earliest(w,l){
   const next=[0,0];let now=0;
   for(const k of w){
      const x=l[k][next[k]++];
      now=Math.max(now,x);
      if(now>x+2)return false;
   }
   return true;
}
function brute(w,l){
   const next=[0,0],v=w.map(k=>l[k][next[k]++]);
   function run(i,last){
      if(i===v.length)return true;
      for(let x=v[i];x<=v[i]+2;x++)if(x>=last&&run(i+1,x))return true;
      return false;
   }
   return run(0,0);
}
function sorted(l,at,tie=1){
   return l.flatMap((lo,k)=>lo.map((x,j)=>({k,j,t:x+(Array.isArray(at)?at[k]:at)})))
           .sort((a,b)=>a.t-b.t||tie*(a.k-b.k)||a.j-b.j).map(x=>x.k);
}
const m={configurations:0,order_checks:0,feasible_orders:0,certain_count:0,ambiguous_count:0,holes:0,hole_witness:null,mixed_agree:0,mixed_agree_ambiguous:0,mixed_witness:null,
   two_endpoint_agreement:0,agree_but_ambiguous:0,ambiguous_after_opposite_tie:false,witness:null};
for(const a of slots)for(const b of slots){
   const l=[a,b];m.configurations++;
   const valid=[];
   for(const w of words){
      const x=earliest(w,l),y=brute(w,l);
      assert.equal(x,y);m.order_checks++;
      if(x)valid.push(w);
   }
   m.feasible_orders+=valid.length;
   const q=[...new Set(valid.map(xor))].sort((a,b)=>a-b);
   m.certain_count+=Number(q.length===1);m.ambiguous_count+=Number(q.length>1);
   if(q.length<q.at(-1)-q[0]+1){m.holes++;if(!m.hole_witness)m.hole_witness={windows:l,possible_counts:q};}
   const mix1=xor(sorted(l,[0,2])),mix2=xor(sorted(l,[2,0]));
   assert.ok(q.includes(mix1)&&q.includes(mix2));
   if(mix1===mix2){m.mixed_agree++;if(q.length>1){m.mixed_agree_ambiguous++;if(!m.mixed_witness)m.mixed_witness={windows:l,mixed_count:mix1,possible_counts:q};}}
   const p=xor(sorted(l,0)),r=xor(sorted(l,2));
   assert.ok(q.includes(p)&&q.includes(r));
   if(p===r){
      m.two_endpoint_agreement++;
      if(q.length>1){m.agree_but_ambiguous++;
         if(!m.witness)m.witness={windows:l,endpoint_count:p,possible_counts:q};
         if(xor(sorted(l,0,-1))===p)m.ambiguous_after_opposite_tie=true;
      }
   }
}
console.log(JSON.stringify(m,null,2));
