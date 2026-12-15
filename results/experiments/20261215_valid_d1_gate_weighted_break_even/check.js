// Usage: node check.js ../20261215_valid_d1_hist_lz_past_amplitude_gate/metrics.json
const fs=require("node:fs");
const evaluate=(o)=>{const B=o.TWIN,d=60-B;return Object.fromEntries(["vote","prior_amp"].map(k=>{const a=o[k], R=a.oracle-B,H=a.oracle-a.score,W=R+H;if(Math.abs(B+R-H-a.score)>1e-10||R<0||H<0)throw Error(k);return [k,{R,H,W,weighted_precision_now:100*R/W,weighted_precision_target_same_budget:50*(1+d/W),damage_to_avoid_same_repairs:100*(H-(R-d))/H,required_oracle_repairs_fraction_if_no_damage:100*d/R}]}));};
console.log(JSON.stringify(evaluate(JSON.parse(fs.readFileSync(process.argv[2],"utf8"))),null,2));
