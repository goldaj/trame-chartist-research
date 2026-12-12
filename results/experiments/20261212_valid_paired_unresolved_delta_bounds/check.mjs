function need(b){if(!b)throw Error('fixture');}
const ratio=(n0,n1,d0,d1)=>(d0/n0+d1/n1)/2;
function lower(n0,n1,d0,d1,m00,m01,m10,m11){
  let low=Infinity,arg=null;
  for(let k=0;k<=m00+m11;k++){
    const z=ratio(n0+m10+k,n1+m01+m00+m11-k,d0-m10,d1-m01);
    if(z<low){low=z;arg=k;}
  }
  return [low,arg];
}
function brute(n0,n1,d0,d1,m00,m01,m10,m11){
  let lo=Infinity,hi=-Infinity;
  for(let a=0;a<=m00;a++)for(let b=0;b<=m01;b++)
  for(let c=0;c<=m10;c++)for(let d=0;d<=m11;d++){
    const nA=a+b+c+d, nB=m00+m01+m10+m11-nA;
    const r=ratio(n0+nA,n1+nB,d0+b-c,d1+(m10-c)-(m01-b));
    lo=Math.min(lo,r);hi=Math.max(hi,r);
  }
  return [lo,hi];
}
let checked=0,unsafe_naive=0,example=null;
for(let n0=1;n0<=3;n0++)for(let n1=1;n1<=3;n1++)
for(let d0=-n0;d0<=n0;d0++)for(let d1=-n1;d1<=n1;d1++)
for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)for(let c=0;c<=2;c++)for(let d=0;d<=2;d++){
  const [lo,hi]=brute(n0,n1,d0,d1,a,b,c,d);
  const x=lower(n0,n1,d0,d1,a,b,c,d),up=-lower(n0,n1,-d0,-d1,a,c,b,d)[0];
  need(Math.abs(lo-x[0])<1e-14&&Math.abs(hi-up)<1e-14);
  checked++;
  const naive=ratio(n0+c+d,n1+b+a,d0-c,d1-b);
  if(naive>lo+1e-14){
    unsafe_naive++;
    if(!example&&a+b+c+d>1&&naive>0&&lo<0)example={n0,n1,d0,d1,missing:[a,b,c,d],naive,lo,adversarial_agreement_class0:x[1]};
  }
}
need(example!==null);
const r={checked,unsafe_naive,example};

console.log(JSON.stringify(r));
