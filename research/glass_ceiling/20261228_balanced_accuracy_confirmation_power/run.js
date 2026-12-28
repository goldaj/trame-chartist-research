function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 function bin(n,p){
  let a=Array(n+1).fill(0);if(p===0){a[0]=1;return a}if(p===1){a[n]=1;return a}
  let mode=Math.floor((n+1)*p);a[mode]=1;
  for(let k=mode;k>0;k--)a[k-1]=a[k]*k/(n-k+1)*(1-p)/p;
  for(let k=mode;k<n;k++)a[k+1]=a[k]*(n-k)/(k+1)*p/(1-p);
  let z=a.reduce((s,v)=>s+v,0);a=a.map(v=>v/z);assert(Math.abs(a.reduce((s,v)=>s+v,0)-1)<1e-10,"mass");return a;
 }
 function delta(n0,n1){return Math.sqrt(Math.log(20)*(1/n0+1/n1)/8)}
 function power(n0,n1,p0,p1,th){
  let a=bin(n0,p0),b=bin(n1,p1),tail=Array(n1+2).fill(0);for(let k=n1;k>=0;k--)tail[k]=tail[k+1]+b[k];
  let z=0;for(let k=0;k<=n0;k++){let j=Math.ceil(n1*(2*th-k/n0)-1e-12);z+=a[k]*tail[Math.min(n1+1,Math.max(0,j))]}
  return z;
 }
 let checks=0;for(let n0=1;n0<=6;n0++)for(let n1=1;n1<=6;n1++)for(let p0 of [.25,.5,.75])for(let p1 of [.25,.5,.75])for(let th of [.5,.6,.75]){
   let a=bin(n0,p0),b=bin(n1,p1),z=0;for(let x=0;x<=n0;x++)for(let y=0;y<=n1;y++)if(.5*(x/n0+y/n1)>=th-1e-12)z+=a[x]*b[y];
   assert(Math.abs(z-power(n0,n1,p0,p1,th))<1e-10,"direct enumeration");checks++;
 }
 let out=[];for(let n of [500,731,1462,3650,10000,15000])for(let f of [.5,.45]){
  let n0=Math.floor(f*n),n1=n-n0,margin=delta(n0,n1),th=.60+margin;
  for(let ba of [.60,.62,.65])for(let gap of [0,.15,-.15]){
   let p0=ba+gap,p1=ba-gap;let z=power(n0,n1,p0,p1,th);assert(z>=-1e-12&&z<=1+1e-12,"probability");
   if(ba===.60)assert(z<=.05+1e-8,"one sided null bound");
   out.push({n,n0,n1,ba,p0,p1,margin,threshold:th,probability_pass:z,raw_expected:(n0*p0+n1*p1)/n});
  }
 }
 return {checks,scenarios:out.length,rows:out};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));