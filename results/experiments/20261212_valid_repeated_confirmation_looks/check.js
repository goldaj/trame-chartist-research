function step(a,p){
 let u=Array(a.length+1).fill(0);
 for(let i=0;i<a.length;i++){u[i]+=a[i]*(1-p);u[i+1]+=a[i]*p;}
 return u;
}
function cutoff(n,p0,alpha){
 let w=[1];for(let i=0;i<n;i++)w=step(w,p0);
 let tail=0;
 for(let k=n;k>=0;k--){tail+=w[k];if(tail>=alpha)return k+1;}
 return 0;
}
function observe(p,p0,alpha,looks){
 const thresholds=Object.fromEntries(looks.map(n=>[n,cutoff(n,p0,alpha)]));
 let w=[1],prob=0;
 for(let n=1;n<=Math.max(...looks);n++){
   w=step(w,p);if(thresholds[n]!==undefined){
      for(let k=thresholds[n];k<=n;k++){prob+=w[k];w[k]=0;}
   }
 }
 if(Math.abs(w.reduce((a,b)=>a+b,0)+prob-1)>1e-12)throw Error("probability mass");
 return {thresholds,prob};
}
let f=observe(.61,.60,.25,[4,8]),check=0;
for(let a=0;a<2**8;a++){
 let first=0,all=0;
 for(let k=0;k<8;k++){let j=a>>k&1;all+=j;if(k<4)first+=j;}
 if(first>=f.thresholds[4]||all>=f.thresholds[8])check+=.61**all*.39**(8-all);
}
if(Math.abs(check-f.prob)>1e-12)throw Error("brute force");
const rows=[.58,.60,.65].map(p=>({p,one:observe(p,.60,.05,[52]),four:observe(p,.60,.05,[13,26,39,52]),adjusted:observe(p,.60,.0125,[13,26,39,52])}));
console.log(JSON.stringify({fixture:256,rows},null,2));
