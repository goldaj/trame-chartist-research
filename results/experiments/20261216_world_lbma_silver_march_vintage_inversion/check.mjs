const f=1125154, original=1249000, revised=1143194, april=1153154;
const pct=(x,y)=>100*(x/y-1);
const ds=(a,b)=>(Date.parse(b)-Date.parse(a))/86400000;
console.log(JSON.stringify({march_initial_est_pct:pct(original,f),march_corrected_pct:pct(revised,f),
 revision_est_pct:pct(revised,original),april_eligible_pct:pct(april,revised),april_mixed_pct:pct(april,original),
 days_between_attested_documents:ds("2021-04-09","2021-05-10")},null,2));
