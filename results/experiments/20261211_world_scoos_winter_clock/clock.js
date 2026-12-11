function run(){
 const f=new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",hourCycle:"h23",timeZoneName:"short"});
 function parts(t){return Object.fromEntries(f.formatToParts(t).map(x=>[x.type,x.value]));}
 return Object.fromEntries(["2016-01-05","2016-03-31","2016-06-30"].map(d=>{
  const base=Date.parse(d+"T00:00:00Z");
  const matches=Array.from({length:24},(_,i)=>base+i*3600000).filter(t=>parts(t).hour==="14"&&parts(t).minute==="00"&&[parts(t).year,parts(t).month,parts(t).day].join("-")===d);
  if(matches.length!==1)throw Error(d);
  const local=matches[0],printed=base+18*3600000;
  // Printed EDT interpreted literally. A discrepancy is excluded from a strict hour-of-release replay.
  const conservative=Math.max(local,printed);
  return [d,{printedEDTISO:new Date(printed).toISOString(),civilZone:parts(local).timeZoneName,civil14ISO:new Date(local).toISOString(),conflict:local!==printed,
    strictH1:local===printed?new Date(local+3600000).toISOString():null,
    strictD1:local===printed?new Date(base+86400000).toISOString():null,
    civilGuardH1:new Date(conservative+3600000).toISOString(),dateOnlyNextUtcDay:new Date(base+86400000).toISOString()}];
 }));
}
console.log(JSON.stringify(run()));
