const R=n=>Array.from({length:n},(_,i)=>i);
const check=(x,s)=>{if(!x)throw Error(s)};
function area(x,t,f){
 let y=0;
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(x[i]>0&&x[j]<0){
   let a=t[i]<t[j]?1:t[i]>t[j]?-1:f==="file"?(i<j?1:-1):f;
   y+=a*x[i]*(-x[j]);
 }return y;
}
const variants=(n,base)=>R(base**n).map(k=>R(n).map(()=>{let r=k%base;k=Math.floor(k/base);return r;}));
let results={};
for(let d of [0,1,2]){
 let count={cases:0,assignments:0,strict_certificates:0,positive:0,negative:0,both_signs:0,nonzero_nominal_not_guaranteed:0,all_zero:0};
 for(let mask of R(16))for(let t of variants(4,3)){
   let x=R(4).map(i=>((mask>>i)&1?1:-1)*(i+1));
   let lo=area(x,t.map((v,i)=>v+(x[i]>0?d:0)),-1);
   let hi=area(x,t.map((v,i)=>v+(x[i]<0?d:0)),1);
   let l=Infinity,r=-Infinity;
   for(let q of variants(4,1+d)){
     let ts=t.map((v,i)=>v+q[i]);l=Math.min(l,area(x,ts,-1));r=Math.max(r,area(x,ts,1));count.assignments++;
   }
   check(l===lo&&r===hi,"bounds exact");
   let nom=area(x,t,"file");check(lo<=nom&&nom<=hi,"nominal feasible");
   count.cases++;count.strict_certificates+=+(lo>0||hi<0);count.positive+=+(lo>0);count.negative+=+(hi<0);
   count.both_signs+=+(lo<0&&hi>0);count.nonzero_nominal_not_guaranteed+=+(nom!==0&&lo<=0&&hi>=0);
   count.all_zero+=+(lo===0&&hi===0);
 }
 results[d]=count;
}
console.log(JSON.stringify(results,null,2));
