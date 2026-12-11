// Node.js, pinned original release identities and published table A cells (not today's time series).
const rows=[
 ["2021-01","2021-02-05","02052021","USDL-21-0158",61.4,6.3,49,null,null,-.1],
 ["2021-02","2021-03-05","03052021","USDL-21-0365",61.4,6.2,379,0,-.1,null],
 ["2021-03","2021-04-02","04022021","USDL-21-0582",61.5,6.0,916,.1,-.2,null],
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
if(out.map(x=>x.gate.slice(11,16)).join()!=="14:30,14:30,13:30"||out[0].delta_participation!==null)throw Error("fixture");
console.log(JSON.stringify(out,null,2));