// node check.mjs h1.json d1.json d1count.json
import {readFileSync} from "node:fs";
export function inspect(source,base) {
 const out={};
 for (const [year,v] of Object.entries(source.years??source.months)) {
  const N=v.n, b=v.scores[base].ba_pct;
  const arms=Object.entries(v.scores).filter(([id])=>id!==base);
  const sol=[];
  for(let s=1;s<=Math.floor(N/2);s++){
   const k=N-s, armSol={};
   for(const [id,m] of arms){
    const t=m.repairs-m.harms, diff=m.ba_pct-b; 
    const compatible=d=>d>=-m.harms && d<=m.repairs && Math.abs(50*(d/s+(t-d)/k)-diff)<1e-8;
    if(s===k){
     if(compatible(0)) armSol[id]=null;
    }else{
     const d=Math.round((diff/50-t/k)/(1/s-1/k));
     if(compatible(d))armSol[id]=[d,t-d];
    }
   }
   if(Object.keys(armSol).length===arms.length)sol.push({s,k,armSol});
  }
  out[year]=sol;
 }
 return out;
}
const f=(d,e,n,m)=>50*(d/n+e/m);
if(Math.abs(f(2,-2,80,100)-0.25)>1e-12||f(2,-2,80,100)!==f(-2,2,100,80))throw Error("fixture");
if(process.argv.length===5)for(const [i,b] of ["cut","twin","twin"].entries()) console.log(JSON.stringify(inspect(JSON.parse(readFileSync(process.argv[i+2],"utf8")),b)));
