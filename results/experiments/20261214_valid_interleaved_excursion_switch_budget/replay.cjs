function budget(data) {
const out={},target=60;
for(const [k,d] of Object.entries(data)){
 const matches=[];
 for(let a=1;a<d.n;a++){
  const w=[50/a,50/(d.n-a)];
  if(Object.values(d.masks).every(x=>Math.abs(d.base+w[0]*x.errors[0]+w[1]*x.errors[1]-x.ceiling)<1e-8))matches.push([a,d.n-a]);
 }
 if(matches.length!==1)throw Error(k+" ambiguous denominators "+matches.length);
 const N=matches[0],w=N.map(n=>50/n),x=d.masks.nested;
 const E=x.errors,H=x.class_n.map((n,j)=>n-E[j]);
 const lev=[0,3,5,10].map(h=>{
  const v=[];for(let u=Math.max(0,h-H[1]);u<=Math.min(h,H[0]);u++){
   let need=Infinity;
   for(let a=0;a<=E[0];a++)for(let b=0;b<=E[1];b++)
    if(d.base+w[0]*(a-u)+w[1]*(b-(h-u))>=target-1e-12)need=Math.min(need,a+b);
   v.push(need);
  }
  return {h,best:Math.min(...v),worst:Math.max(...v)};
 });
 let max=null;
 for(let a=0;a<=H[0];a++)for(let b=0;b<=H[1];b++)
  if(d.base+w[0]*(E[0]-a)+w[1]*(E[1]-b)>=target-1e-12)max=Math.max(max??0,a+b);
 out[k]={class_counts:N,repairs:E,harms_possible:H,base:d.base,ceiling:x.ceiling,lev,max};
}
return out;
}
const fs=require('node:fs');console.log(JSON.stringify(budget(JSON.parse(fs.readFileSync(process.argv[2])).metrics),null,2));
