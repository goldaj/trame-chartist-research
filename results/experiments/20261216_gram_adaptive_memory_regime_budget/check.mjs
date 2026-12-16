function exact(k,s,p){
 let q=[Array(k+1).fill(0),Array(k+1).fill(0)];
 q[0][0]=q[1][0]=.5;
 for(let j=0;j<k;j++){
  const z=[Array(k+1).fill(0),Array(k+1).fill(0)];
  for(let state=0;state<2;state++)for(let n=0;n<=j;n++)
   for(let obs=0;obs<2;obs++)for(let future=0;future<2;future++)
    z[future][n+obs]+=q[state][n]*(obs===state?p:1-p)*(future===state?s:1-s);
  q=z;
 }
 let result=0;
 for(let state=0;state<2;state++)for(let n=0;n<=k;n++)
  result+=q[state][n]*((n>k/2?1:0)===state?p:1-p);
 return result;
}
const p=.7,ks=[1,3,7,15],out={};
const near=(x,y)=>Math.abs(x-y)<1e-12;
for(const s of [.6,.75,.9,.98]){
 if(!near(exact(1,s,p),.5+(2*p-1)**2*(s-.5)))throw Error("k=1");
 const rows=ks.map(k=>{
  const a=exact(k,s,p);
  if(!near(exact(k,s,.5),.5))throw Error("unrevealed state");
  return {k,disagree:a,total:.7*.55+.3*a};
 });
 out[s]=rows;
}
if(exact(15,1,p)<=exact(1,1,p))throw Error("one persistent state");
console.log(JSON.stringify({fixed_on_disagree:.5,total_fixed:.535,rows:out},null,2));
