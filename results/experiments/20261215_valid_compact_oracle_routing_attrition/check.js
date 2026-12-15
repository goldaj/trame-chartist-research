function audit(menu,router){
 const p=menu.forward,t=p.sizes["3"], R=router.result.with_age;
 if(p.n!==router.n||Math.abs(p.CUT-router.cut)>1e-10)throw Error("unequal");
 function calc(g){
  const missing=t.transfer-g.conditional_oracle, harmed=g.conditional_oracle-g.score;
  if(missing<0||harmed<0||Math.abs(missing+harmed-(t.transfer-g.score))>1e-10)throw Error("decomposition");
  return {flips:g.flips,fix:g.fixed,harm:g.harmed,score:g.score,gate_oracle:g.conditional_oracle,
   missed_opportunity_points:missing,additional_harm_points:harmed,covered_repairs:g.fixed/t.repair_count,
   repair_fraction_in_gate:g.fixed/g.flips};
 }
 return {n:p.n,cut:router.cut,menu_oracle:t.transfer,total_repairs:t.repair_count,
         disagreement_opportunities:router.disagreements,repair_fraction_in_all:t.repair_count/router.disagreements,
         strict:calc(R.strict),stress:calc(R.budget)};
}
const fs=require('node:fs');
const rows=JSON.parse(fs.readFileSync(process.argv[2],'utf-8'));
console.log(JSON.stringify(audit(rows[0][2],rows[2][2]),null,2));
