import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
export function run(test,classes){
 const {dvol,spot_only,twin}=test.results;
 const a=spot_only.repaired,b=spot_only.new_errors,k=dvol.changed,n=spot_only.changed;
 assert.equal(a+b,n);assert.equal(k,2);assert.equal(twin.full,classes.base);
 const rare=Math.min(...classes.solutions.flatMap(s=>[s.n0,s.n1]));
 return {
 full_n:test.full,matched_n:test.eval,n_eligible:n,oracle_spot_fixes:a,
 perfect_spot_full:twin.full+a/(2*rare),perfect_dvol_full:twin.full+k/(2*rare),
 p_0_fixes_under_uniform_reference:(b*(b-1))/(n*(n-1)),
 p_1_fix_under_uniform_reference:(2*a*b)/(n*(n-1)),
 p_2_fixes_under_uniform_reference:(a*(a-1))/(n*(n-1)),
 simulated_expected_fixes:k*a/n,no_case_labels:true
 };
}
if(process.argv[2])console.log(JSON.stringify(run(...process.argv.slice(2,4).map(x=>JSON.parse(readFileSync(x,"utf8")))),null,2));
