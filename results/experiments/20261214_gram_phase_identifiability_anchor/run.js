const rng=s=>()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)/4294967296};
const r=rng(79691197),N=12500,A=[.5,.6,.7,.8],out={};
const models=['only','orientation_using_state','combined_state','combined_phase','phase_alone','parity_alone','state_shuffled'];
for(const c of A)for(const m of models)out[c+'_'+m]={tp:0,tn:0,p:0,n:0};
let paired=0,ones=0;
function add(k,q,y){const a=out[k];if(y){a.p++;a.tp+=+q;}else{a.n++;a.tn+=+!q;}}
for(let i=0;i<N;i++){
 const a=r()<.5?1:-1,b=r()<.5?1:-1,prod=a*b,u=r(),m=r(),x=r();
 let z=0;
 for(let j=0;j<24;j++){const v=r()<.5+.18*prod*(j%2?-1:1)?1:-1;z+=v*(j%2?-1:1);}
 const likelihood=z*Math.log(.68/.32), E=2/(1+Math.exp(-likelihood))-1;
 for(const f of [1,-1]){
   const state=a*f,phase=b*f,y=(u<.72?state:-state)>0;paired++;ones+=+y;
   for(const c of A){
     const ms=m<c?state:-state,mp=x<c?phase:-phase;
     const a0=(2*c-1)*ms,b0=(2*c-1)*mp;
     add(c+'_only',a0>0,y);
     add(c+'_orientation_using_state',a0*E>0,y);
     add(c+'_combined_state',a0>0,y);
     add(c+'_combined_phase',b0*E>0,y);
     add(c+'_phase_alone',false,y);
     add(c+'_parity_alone',E>0,y);
     add(c+'_state_shuffled',a0*(i%2?1:-1)>0,y);
   }
 }
}
if(ones*2!==paired)throw Error('class pairing failed');
for(const c of A){const A0=out[c+'_only'],B=out[c+'_combined_state'];if(A0.tp!==B.tp||A0.tn!==B.tn)throw Error('symmetry failed');}
for(const v of Object.values(out))v.ba=(v.tp/v.p+v.tn/v.n)/2;
console.log(JSON.stringify({out,paired},null,2));