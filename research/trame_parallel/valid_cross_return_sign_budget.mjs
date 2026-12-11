import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
export function run(m,base){
 assert.equal(base.solutions.length,1);
 const [s]=base.solutions;
 const minClass=Math.min(s.n0,s.n1);
 const cases={};
 for(const [name,x] of Object.entries(m.cohort)){
  const n=Object.values(m.by_month).reduce((a,r)=>a+r[name].with_known_signed_closure,0);assert.equal(n,x.with_known_signed_closure);
  cases[name]={support:n,eligible_fraction:n/x.n,rarity_floor:s.minimum_perfect_corrections/base.base_n,ceiling:base.base+n/(2*minClass),
   closed_but_no_sign_origins:x.with_closure-n,forced_nonzero_frac_of_unknown:x.invented_nonzero_in_fixed_order/x.unknown,month_max:Math.max(...Object.values(m.by_month).map(r=>r[name].with_known_signed_closure))};
 }
 return {cases,no_case_labels:true};
}
if(process.argv[2])console.log(JSON.stringify(run(...process.argv.slice(2,4).map(x=>JSON.parse(readFileSync(x,"utf8")))),null,2));
