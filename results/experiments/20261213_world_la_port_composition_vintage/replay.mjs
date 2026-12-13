const d=86400000;
const x=[
 ["Feb","2021-02-28","2021-03-16","2021-03-17",799315,412884,101208,285223,[799315.40,412884.25,101208.15,285223]],
 ["Mar","2021-03-31","2021-04-14","2021-04-15",957599,490115,122899,344585,[957599.25,490115,122899,344585.25]],
 ["Apr","2021-04-30","2021-05-13","2021-05-14",946966,490127,114449,342391,[946966.35,490126.85,114448.50,342391]]
];
const growth=(a,b)=>100*(a/b-1);
const result=x.map(([mo,end,release,next,total,imp,exp,empty,annual],i)=>{
 [total,imp,exp,empty].forEach((a,j)=>{if(Math.round(annual[j])!==a)throw Error("round");});
 if(Math.abs(total-imp-exp-empty)>1)throw Error("total");
 const gate=Date.parse(next+"T00:00:00-07:00");
 return {mo,days_past_month_end:(Date.parse(release)-Date.parse(end))/d,guard:new Date(gate).toISOString(),
 first_daily:new Date(Math.ceil(gate/d)*d).toISOString(),empty_share_pct:100*empty/total,
 mom_pct:i?[total,imp,exp,empty].map((a,j)=>growth(a,x[i-1][4+j])):null};
});
console.log(JSON.stringify(result,null,2));
