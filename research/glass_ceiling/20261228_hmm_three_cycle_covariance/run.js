function run(){
const A=(q,m)=>{if(!q)throw Error(m)};
let cases=0,checks=0,strict_patterns=0,zero_patterns=0;
for(let m=0;m<=16;m++)for(let a=0;a<=4;a++)for(let b=0;b<=4;b++)for(let c=0;c<=4;c++){
 let z=BigInt(m),p=[BigInt(a),BigInt(b),BigInt(c)],s=p.reduce((a,b)=>a+b),V=3n*p.reduce((a,b)=>a+b*b,0n)-s*s;
 A(V%2n===0n,"integer half");
 let T=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>16n-z+(j===(i+1)%3?3n*z:0n)));
 let M=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>BigInt(i===j))),power=1n;
 for(let k=1;k<=9;k++){
  M=M.map(row=>Array.from({length:3},(_,j)=>row.reduce((q,v,i)=>q+v*T[i][j],0n)));power*=48n;
  let joint=0n;for(let i=0;i<3;i++)for(let j=0;j<3;j++)joint+=M[i][j]*p[i]*p[j];
  let cov=3n*joint-s*s*power,expected=(3n*z)**BigInt(k)*(k%3===0?V:-V/2n);
  A(cov===expected,"covariance");
  if(V!==0n&&z!==0n){A(k%3===0?cov>0n:cov<0n,"orientation");strict_patterns++}
  else {A(cov===0n,"degenerate");zero_patterns++}
  checks+=2;
 }
 cases++;
}
return {cases,checks,strict_patterns,zero_patterns,arithmetic:"exact integer cross-products",example:{rho:"3/4",emissions:["1","0","0"],pattern:["negative","negative","positive"]}}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
