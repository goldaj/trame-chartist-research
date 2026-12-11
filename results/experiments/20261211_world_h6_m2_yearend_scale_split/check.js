const old=[189390,191610,192990,193568],revised=[189391,191611,192990,193567],next=[189765,191801,191970,194173];
function audit(){const release="2020-12-31T21:30:00Z",h8="2020-12-31T21:15:00Z",gate=x=>new Date(Math.ceil(Date.parse(x)/3600000)*3600000).toISOString();
return {names:["SA 13w","SA 4w","SA 1w","NSA 1w"],sameVintageDeltaBillion:next.map((x,i)=>(x-revised[i])/10),revisionBillion:old.map((x,i)=>(revised[i]-x)/10),sameVintagePercent:next.map((x,i)=>100*(x-revised[i])/revised[i]),ageDays:[14,10],rawPublicationDifferenceMinutes:(Date.parse(release)-Date.parse(h8))/60000,sameHourlyGate:gate(release)===gate(h8),gate:gate(release)};}
console.log(JSON.stringify(audit(),null,2));
