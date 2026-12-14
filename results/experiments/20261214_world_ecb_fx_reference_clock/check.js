const fmt=new Intl.DateTimeFormat("en-GB",{timeZone:"Europe/Berlin",timeZoneName:"longOffset",hour:"2-digit"});
const editions=["2016-06-30","2016-07-01"];
const out=editions.map(day=>{
 const d=Date.parse(day+"T00:00:00Z");
 const z=fmt.formatToParts(d+12*3600000).find(a=>a.type==="timeZoneName").value;
 const p=/^GMT([+-])(\d\d):(\d\d)$/.exec(z);if(!p)throw Error(z);
 const offset=(p[1]==="-"?-1:1)*(60*Number(p[2])+Number(p[3]));
 const iso=m=>new Date(d+(m-offset)*60000).toISOString();
 const next=m=>new Date(Math.ceil((d+(m-offset)*60000)/3600000)*3600000).toISOString();
 const scheduled=day<"2016-07-01"?870:960;
 return {day,offset_minutes:offset,snapshot_utc:iso(855),release_nominal_utc:iso(scheduled),
  hourly_snapshot:next(855),hourly_release_nominal:next(scheduled),
  hourly_release_plus60:next(scheduled+60),hourly_obsolete_nominal:next(870)};
});
if(out.some(x=>x.offset_minutes!==120))throw Error("CEST");
console.log(JSON.stringify(out,null,2));