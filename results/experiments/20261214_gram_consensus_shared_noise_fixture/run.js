const rng=s=>()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)/4294967296};
const P=.57,Q=.55,out={};
for(const rho of [0,.25,.5,.75,1,'anti']){
 const r=rng(584441113);let rr=0,ee=0,d=0,rep=0,harm=0,oracle=0,b0=0,left=0,right=0,N=0;
 for(let i=0;i<50000;i++){
  const u=r(),v=r(),sh=r()<rho;const x=u<P,y=(rho==='anti'?1-u:sh?u:v)<P,ref=r()<Q;
  for(const label of [true,false]){
   const a=x===label,b=y===label,c=ref===label,agree=a===b;
   N++;left+=+(a===label);right+=+(b===label);b0+=+(c===label);
   if(x&&y)rr++;if(!x&&!y)ee++;if(!agree)d++;
   if(agree&&a===label&&c!==label)rep++;
   if(agree&&a!==label&&c===label)harm++;
   if(!agree&&c!==label)oracle++;
  }
 }
 const j=rho==='anti'?2*P-1:rho*P+(1-rho)*P*P;
 const e=1-2*P+j,dis=2*(P-j),agree=j+e;
 out[rho]={analytic:{agree,precision_agree:j/agree,net_consensus:Q+(1-Q)*j-Q*e,oracle_dissent:Q+(1-Q)*dis},sim:{agree:(rr+ee)/N,precision_agree:rr/(rr+ee),left:left/N,right:right/N,b0:b0/N,net_consensus:(b0+rep-harm)/N,oracle_dissent:(b0+oracle)/N,rep,harm}};
}
console.log(JSON.stringify(out,null,2));