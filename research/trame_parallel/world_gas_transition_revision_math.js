function audit(){
 let n=0, flat=0, reversed=0, witness=null;
 for(let i=1;i<=8;i++)for(let d=-20;d<=20;d++)for(let e=-20;e<=20;e++)for(let change=-10;change<=10;change++){
  const old0=2500,old1=old0+change,new0=old0+d,new1=old1+e;
  const r0=(9-i)*old0+(i-1)*new0, r1=(8-i)*old1+i*new1;
  const delta8=r1-r0;
  if(delta8!==8*change+i*e-(i-1)*d)throw Error('identity');
  n++;if(change===0&&d===e&&d!==0){if(delta8!==d)throw Error('drift');flat++;}
  if(change*delta8<0){reversed++;witness??={i,initial:change,oldSampleBias0:d,oldSampleBias1:e,revised:delta8/8};}
 }
 return {checks:n,constant_offset_false_moves:flat,sign_reversal_cases:reversed,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
