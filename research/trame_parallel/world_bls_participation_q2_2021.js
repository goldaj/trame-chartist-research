// Node.js, pinned original release identities and published table A cells (not today's time series).
const rows=[
 ["2021-04","2021-05-07","05072021","USDL-21-0816",61.7,6.1,266,.2,.1,null],
 ["2021-05","2021-06-04","06042021","USDL-21-0980",61.6,5.8,559,-.1,-.3,null],
 ["2021-06","2021-07-02","07022021","USDL-21-1224",61.6,5.9,850,0,.1,null],
];
const tz=new Intl.DateTimeFormat("en-CA",{timeZone:"America/New_York",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",hourCycle:"h23"});
const out=rows.map(([reference,day,url,release,participation,unemployment,payroll_k,delta_participation,delta_unemployment,participation_table_C_adjusted])=>{
 const base=Date.parse(day+"T00:00:00Z");
 const available=[13,14].map(h=>base+h*3600000+30*60000).find(t=>{
   const f=Object.fromEntries(tz.formatToParts(t).map(x=>[x.type,x.value]));
   return f.hour==="09"&&f.minute==="30"&&f.year+"-"+f.month+"-"+f.day===day;
 });
 if(!available)throw Error("publication time");
 return {reference,original:"https://www.bls.gov/news.release/archives/empsit_"+url+".htm",release,participation,unemployment,payroll_k,delta_participation,delta_unemployment,participation_table_C_adjusted,gate:new Date(available).toISOString()};
});
if(out.map(x=>x.gate.slice(11,16)).join()!=="13:30,13:30,13:30")throw Error("fixture");
const revisions=[
 {reference:"2021-04",gate:out[1].gate,payroll_k:278,source:out[1].original},
 {reference:"2021-04",gate:out[2].gate,payroll_k:269,source:out[2].original},
 {reference:"2021-05",gate:out[2].gate,payroll_k:583,source:out[2].original}
];
const asOf=(ref,t)=>[...out,...revisions].filter(x=>x.reference===ref&&Date.parse(x.gate)<=t).sort((a,b)=>a.gate.localeCompare(b.gate)).at(-1)?.payroll_k;
const check=out[2].gate;
if(asOf("2021-04",Date.parse(check)-1)!==278||asOf("2021-04",Date.parse(check))!==269||asOf("2021-05",Date.parse(check)-1)!==559||asOf("2021-05",Date.parse(check))!==583||asOf("2021-04",Date.parse(out[1].gate)-1)!==266)throw Error("clock leakage");
console.log(JSON.stringify({initial:out,revisions},null,2));