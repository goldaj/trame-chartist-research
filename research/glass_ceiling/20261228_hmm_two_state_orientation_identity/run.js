function run(){
const A=(q,m)=>{if(!q)throw Error(m)};
let cases=0,checks=0,positive=0,negative=0,zero=0,maxerr=0,examples={};
for(let i=1;i<=16;i++)for(let j=1;j<=16;j++)for(let a=0;a<=16;a++)for(let b=0;b<=16;b++){
 const x=i/16,y=j/16,p=[a/16,b/16],pi=[y/(x+y),x/(x+y)],l=1-x-y,T=[[1-x,x],[y,1-y]],mean=pi[0]*p[0]+pi[1]*p[1];
 let cov1=null,M=[[1,0],[0,1]];
 for(let k=1;k<=8;k++){
 M=M.map(row=>[row[0]*T[0][0]+row[1]*T[1][0],row[0]*T[0][1]+row[1]*T[1][1]]);
 let joint=0;for(let s=0;s<2;s++)for(let t=0;t<2;t++)joint+=pi[s]*M[s][t]*p[s]*p[t];
 let cov=joint-mean*mean,exact=pi[0]*pi[1]*(p[1]-p[0])**2*l**k,err=Math.abs(cov-exact);maxerr=Math.max(err,maxerr);A(err<3e-15,"covariance");
 if(k===1)cov1=exact;
 if(k%2===0)A(cov>=-3e-15,"even lag");
 if(mean>0&&mean<1){let delta=joint/mean-(mean-joint)/(1-mean);A(Math.abs(delta-exact/(mean*(1-mean)))<8e-15,"conditional contrast");checks++}
 checks+=2;
 }
 if(cov1>0)positive++;else if(cov1<0)negative++;else zero++;cases++;
}
return {cases,checks,positive,negative,zero,maxerr,examples:[{p01:.1,p10:.1,emission:[.1,.9],lambda:.8},{p01:.9,p10:.9,emission:[.1,.9],lambda:-.8}]}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
