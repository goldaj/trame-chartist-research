import fs from 'node:fs';
const close=(a,b)=>Math.abs(a-b)<1e-12;
function compute(c,v,b){
 const D=b.D,base=D.base,n=D.n,errors=D.reported_errors,combo=[], cfe=c.arms.notice_72, vol=v.shared_overlap.all;
 if(c.n_all!==n||!close(base,c.baseline_all)||c.n_local!==455||vol.n!==730)throw Error('views');
 for(let n0=1;n0<n;n0++){
  const n1=n-n0;if(n0===n1)continue;
  const e0=Math.round((2*(1-base)-errors/n1)/(1/n0-1/n1)),e1=errors-e0;
  if(e0<0||e1<0||e0>n0||e1>n1||!close(.5*(e0/n0+e1/n1),1-base))continue;
  for(let f0=0;f0<=cfe.existing_errors;f0++){
   const f1=cfe.existing_errors-f0;
   if(!close(base+.5*(f0/n0+f1/n1),cfe.oracle_all))continue;
   const [u0,u1]=vol.union,combined=base+.5*((f0+u0)/n0+(f1+u1)/n1);
   const still=Math.max(0,Math.ceil((.60-combined)*2*Math.min(n0,n1)));
   combo.push({n0,n1,cfe_class:[f0,f1],venue_class:[u0,u1],combined,additional_best_case_repairs:still});
  }
 }
 if(!combo.length)throw Error('no compatible counts');
 return {n,base,total_covered_repairs:cfe.existing_errors+vol.union.reduce((a,b)=>a+b),min:Math.min(...combo.map(v=>v.combined)),max:Math.max(...combo.map(v=>v.combined)),solutions:combo};
}
console.log(JSON.stringify(compute(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));