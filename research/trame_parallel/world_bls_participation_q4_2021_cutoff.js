// Node.js, pinned original release identities and published table A cells (not today's time series).
const rows=[
 ["2021-10","2021-11-05","11052021","USDL-21-1930",61.6,4.6,531,0,-.2,null],
 ["2021-11","2021-12-03","12032021","USDL-21-2075",61.8,4.2,210,.2,-.4,null],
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
if(out.map(x=>x.gate.slice(11,16)).join()!=="13:30,14:30")throw Error("fixture");
const revisions=[
 {reference:"2021-08",gate:out[0].gate,payroll_k:483,source:out[0].original},
 {reference:"2021-09",gate:out[0].gate,payroll_k:312,source:out[0].original},
 {reference:"2021-09",gate:out[1].gate,payroll_k:379,source:out[1].original},
 {reference:"2021-10",gate:out[1].gate,payroll_k:546,source:out[1].original}
];
const prior=[
 {reference:"2021-08",gate:"2021-10-08T13:30:00Z",payroll_k:366},
 {reference:"2021-09",gate:"2021-10-08T13:30:00Z",payroll_k:194}
];
const asOf=(ref,t)=>[...out,...prior,...revisions].filter(x=>x.reference===ref&&Date.parse(x.gate)<=t).sort((a,b)=>a.gate.localeCompare(b.gate)).at(-1)?.payroll_k;
const f=Date.parse(out[0].gate),s=Date.parse(out[1].gate),end=Date.UTC(2022,0,1);
if(asOf("2021-09",f-1)!==194||asOf("2021-09",f)!==312||asOf("2021-09",s-1)!==312||asOf("2021-09",s)!==379||asOf("2021-10",s-1)!==531||asOf("2021-10",s)!==546||asOf("2021-12",end)!==undefined)throw Error("clock leakage");
console.log(JSON.stringify({initial:out,revisions},null,2));