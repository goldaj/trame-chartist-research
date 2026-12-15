const F=new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",hour:"2-digit",hourCycle:"h23"});
const cases=[["2020-03-03",10,null],["2020-03-15",17,10],["2020-03-23",8,null]];
function run(){return cases.map(([date,pub,meeting])=>{
 const offset=Number(F.format(Date.parse(date+"T12:00:00Z")))-12;
 return {date,pub_utc:pub-offset,from_utc_midnight:pub-offset,from_meeting_utc:meeting===null?null:pub-meeting};
})}

console.log(JSON.stringify(run(),null,2));
