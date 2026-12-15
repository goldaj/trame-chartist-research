const fs=require("node:fs"),crypto=require("node:crypto");
const pins=["8d989a2fb4aa0f4b562e27336e4b26f1293c1268","c7b350e72c1c39091f09b814223882e1c3592d6a"];
const x=process.argv.slice(2,4).map((p,i)=>{
 const b=fs.readFileSync(p);if(crypto.createHash('sha1').update(Buffer.concat([Buffer.from('blob '+b.length+'\0'),b])).digest('hex')!==pins[i])throw Error('wrong blob');
 return JSON.parse(b);
});
const compute=(p,q)=>{
 const D={};
 for(const yr of ["2020","2021"]){
  const z=p.by[yr],w=q.data[yr],classes=w.bound.den;
  if(z.n!==classes[0]+classes[1]||z.n!==w.n||Math.abs(z.base-w.scores.TWIN.ba)>1e-14)throw Error("different cohort");
  const min=50/Math.max(...classes),max=50/Math.min(...classes);
  for(const key of ["diversity_oracle","six"]){
   const H=100*z[key]-60;const lowerRepairs=Math.ceil(100*(z[key]-z.base)/max-1e-10);
   const worst=H>=0?Math.floor(H/max):-1,best=H>=0?Math.floor(H/min):-1;
   if(best>=0&&lowerRepairs<best)throw Error("insufficient guaranteed ambiguity");
   (D[yr]??={classes,n:z.n,twin:z.base})[key]={oracle:z[key],headroom_pp:H,budget_guaranteed:worst,budget_optimistic_upper:best,at_least_repairs:lowerRepairs,min_cost_pp:min,max_cost_pp:max};
  }
 }
 return {year2019:{n:p.by["2019"].n,diversity_oracle:p.by["2019"].diversity_oracle,six:p.by["2019"].six},data:D};
};
console.log(JSON.stringify(compute(...x),null,2));
