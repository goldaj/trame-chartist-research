const vals=[1,4,12],out={fixtures:0,MAE_strict:0,MSE_strict:0,equal_both:0,max_MAE_waste:0,max_MSE_waste:0};
for(let i=0;i<=10;i++)for(let j=0;j<=10-i;j++){
 const n=[i,j,10-i-j],med=vals[(i>=5)?0:(i+j>=5)?1:2];
 const mean=vals.reduce((s,v,k)=>s+v*n[k],0)/10;
 const L=(x,p)=>vals.reduce((s,v,k)=>s+n[k]*Math.abs(v-x)**p,0)/10;
 for(let a=10;a<=120;a++){
  const x=a/10;
  if(L(x,1)<L(med,1)-1e-10||L(x,2)<L(mean,2)-1e-10)throw Error("bad minimum");
 }
 const ma=L(mean,1)-L(med,1),ms=L(med,2)-L(mean,2);
 out.fixtures++;
 out.MAE_strict+=+(ma>1e-10);out.MSE_strict+=+(ms>1e-10);out.equal_both+=+(ma<1e-10&&ms<1e-10);
 out.max_MAE_waste=Math.max(out.max_MAE_waste,ma);out.max_MSE_waste=Math.max(out.max_MSE_waste,ms);
}
const A=[1,1,1,1,6],B=[3,3,3,3,6];
const tokens=u=>u.map(x=>x<4?0:x<8?1:2);
if(tokens(A).join()!==tokens(B).join()||A[2]===B[2])throw Error("bad quantization fixture");
console.log(JSON.stringify({out,fixture:{A,B,tokens:tokens(A),medians:[A[2],B[2]]}},null,2));
