/* D1-603: number scale 0.1 USD bn, same four editions. */
const rows=[
 ["jy0360","2021-07","2021-09-16",1260,104,-289,-2,-54],
 ["jy0414","2021-08","2021-10-18",910,516,80,-209,6],
 ["jy0489","2021-09","2021-11-16",-268,89,-127,-76,18],
 ["jy0537","2021-10","2021-12-15",1430,-509,-224,73,6]
];
function against(a,b){return !a||!b?null:Math.sign(a)!==Math.sign(b);}
function audit(){
 const checks=rows.map(([id,month,release,tot,t,e,T,E])=>{
  const p=[t,e], f=[T,E], c=[t+T,e+E];
  const rp=tot-t-e,rc=tot-c[0]-c[1];
  return {id,month,release,total:tot/10,private:p.map(v=>v/10),official:f.map(v=>v/10),combined:c.map(v=>v/10),
   sign_disagrees:Object.fromEntries([["private",p],["official",f],["combined",c]].map(([k,a])=>[k,a.map(n=>against(n,tot))])),
   residual_private:rp/10,residual_combined:rc/10,residual_private_share:rp/tot,residual_combined_share:rc/tot};
 });
 const k=["private","official","combined"];
 return {checks,editions_any_opposition:Object.fromEntries(k.map(a=>[a,checks.filter(x=>x.sign_disagrees[a].includes(true)).length])),
  flipped_vs_private:checks.flatMap(x=>x.sign_disagrees.private.map((p,j)=>p===x.sign_disagrees.combined[j]?null:[x.month,j]).filter(Boolean))};
}
const a=audit();
if(JSON.stringify(a)!==JSON.stringify(audit())||a.editions_any_opposition.private!==3||a.checks[3].residual_combined!==208.4||a.flipped_vs_private.length!==0)throw Error("Check");
console.log(JSON.stringify({protocol:"b2367450e80d73d290b6cb496436cde35b659828",...a,btc_fit:false},null,2));
