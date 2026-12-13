// node fixture.cjs (no dependencies). All masses in sixteenths.
const assert=require("node:assert/strict");
const cut=6,K=(arrival)=>2**(arrival-2);
const sign=(lo,hi)=>lo>0?1:hi<0?-1:0;
const res={words:243,enumerated:0,naive_nonzero:0,certified_actual:0,certified_age_only:0,naive_nonzero_uncertain:0,age_only_misses_late_risk:0,late_can_reverse_sign:0};
let ageExample=null,lateExample=null,reverseExample=null;
for(let i=0;i<243;i++){
 let n=i;const w=Array.from({length:5},()=>{const v=n%3-1;n=Math.floor(n/3);return v;});
 const nonzero=w.flatMap((x,k)=>x?[[x,k+2]]:[]);
 let naive=0,lo=0,hi=0,aq=0,az=0,L=Infinity,U=-Infinity;
 for(const [x,t] of nonzero){
  naive+=x*K(t);
  const a=[x*K(t),x*K(Math.min(cut,t+2))];
  aq+=Math.min(...a);az+=Math.max(...a);
  if(t+2>cut)a.push(0);
  lo+=Math.min(...a);hi+=Math.max(...a);
 }
 function rec(j,s){
  if(j===nonzero.length){L=Math.min(L,s);U=Math.max(U,s);res.enumerated++;return;}
  const [x,t]=nonzero[j];
  for(let d=0;d<=2;d++)rec(j+1,s+(t+d<=cut?x*K(t+d):0));
 }
 rec(0,0);assert.equal(lo,L);assert.equal(hi,U);
 const bound=sign(lo,hi),age=sign(aq,az);
 if(bound){assert.equal(bound,Math.sign(naive));assert.equal(bound,age);}
 res.naive_nonzero+=+!!naive;res.certified_actual+=+!!bound;res.certified_age_only+=+!!age;
 if(naive&&!bound)res.naive_nonzero_uncertain++;
 if(age&&!bound){res.age_only_misses_late_risk++;if(age>0?lo<0:hi>0){res.late_can_reverse_sign++;reverseExample??={w,naive,age:[aq,az],actual:[lo,hi]};}lateExample??={w,naive,age:[aq,az],actual:[lo,hi]};}
 if(naive&&!age&&nonzero.every(([,t])=>t+2<=cut)&&!ageExample)ageExample={w,naive,age:[aq,az],actual:[lo,hi]};
}
console.log(JSON.stringify({counts:res,ageExample,lateExample,reverseExample},null,2));