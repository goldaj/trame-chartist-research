function run(){let checks=0,comparisons=0,guaranteed=0,flips=0,examples=[],zeroA=0;
const A=(x,m)=>{if(!x)throw Error(m)};
let priors=[[1,1024,1,128],[1,240,3,512],[1,128,27,1024],[1,36,2,21],[1,8,1,2]];
for(let n0=1;n0<=32;n0++)for(let n1=1;n1<=32;n1++)for(let a=0;a<=n0;a++)for(let b=0;b<=n1;b++){
let z=b*(n0+4)-a*(n1+4),w=n0-n1;
for(let [p,q,r,s] of priors){let d1=(z*q+p*w)>0,d2=(z*s+r*w)>0,direct1=(b*q+p)*(n0+4)>(a*q+p)*(n1+4),direct2=(b*s+r)*(n0+4)>(a*s+r)*(n1+4);A(d1===direct1&&d2===direct2,"cross product");checks+=2;
let safe=Math.abs(w)*p<q&&Math.abs(w)*r<s;if(safe){A(d1===d2,"uniform bound");guaranteed++;checks++}
if(z===0){A(d1===d2,"zero root");zeroA++;checks++}
if(d1!==d2){flips++;if(examples.length<5)examples.push({n0,n1,cell0:a,cell1:b,z,w,alpha:[p,q],beta:[r,s]})}comparisons++;
}}return {checks,comparisons,guaranteed,flips,zeroA,examples,priors}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));