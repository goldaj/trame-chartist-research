// Node.js. Date and clock rules only, no prices.
const t=Date.parse("2015-03-20T15:00:00Z");
const tz=name=>new Intl.DateTimeFormat("en",{timeZone:name,hour:"2-digit",minute:"2-digit",hourCycle:"h23"});
const lon=tz("Europe/London"),ny=tz("America/New_York");
const out={date:"2015-03-20",auctionStartLON:lon.format(t),auctionStartNY:ny.format(t),
  sponsorEffectiveNY:ny.format(t+1800000),nyCutoff:ny.format(t+3600000),minutesFromEffectToCutoff:30};
if(out.auctionStartNY!=="11:00"||out.sponsorEffectiveNY!=="11:30"||out.nyCutoff!=="12:00")throw Error("clock");
console.log(JSON.stringify(out,null,2));
