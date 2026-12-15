const run=()=>{
const f=new Intl.DateTimeFormat("en-GB",{timeZone:"America/New_York",hour:"2-digit",minute:"2-digit",hourCycle:"h23"});
const mid=new Intl.DateTimeFormat("en-GB",{timeZone:"America/Chicago",hour:"2-digit",minute:"2-digit",hourCycle:"h23"});
const tests=["2019-01-16","2020-07-08","2020-04-01"];
const rows=tests.map((day)=>{const t=Date.parse(day+"T00:00:00Z");
 const hit=[12,13].map(x=>t+(x*60+30)*60000).filter(x=>f.format(x)==="08:30");
 if(hit.length!==1)throw Error(day);
 return {day,scheduled_utc:new Date(hit[0]).toISOString(),conservative_if_only_vintage_date:new Date([5,6].map(x=>t+(24+x)*3600000).filter(x=>mid.format(x)==='00:00')[0]).toISOString()};
});
const gap=(Date.parse(tests[2])-Date.parse("2020-03-13"))/86400000;
if(rows[0].scheduled_utc.slice(11,16)!=="13:30"||rows[1].scheduled_utc.slice(11,16)!=="12:30"||gap!==19)throw Error("bad frame");
return {calendar_examples:rows,documented_gap_days:gap,n_exported_vintages:0};};
console.log(JSON.stringify(run(),null,2));
