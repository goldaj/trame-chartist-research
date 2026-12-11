const rows=[["2018-03-22","2018-03-26"],["2018-03-19","2018-03-21"],["2018-03-15","2018-03-19"],["2018-03-02","2018-03-02"],["2018-02-15","2018-02-20"],["2018-02-12","2018-02-14"],["2018-02-09","2018-02-13"],["2018-02-08","2018-02-09"],["2018-02-06","2018-02-06"],["2018-02-01","2018-02-02"],["2018-01-22","2018-01-22"],["2018-01-19","2018-01-22"],["2018-01-12","2018-01-17"],["2018-01-08","2018-01-09"],["2017-12-22","2017-12-26"],["2017-12-18","2017-12-20"],["2017-12-15","2017-12-18"],["2017-12-06","2017-12-06"],["2017-12-04","2017-12-04"],["2017-12-01","2017-12-04"],["2017-11-30","2017-12-04"],["2017-11-15","2017-11-20"],["2017-11-13","2017-11-15"],["2017-10-19","2017-10-23"],["2017-10-16","2017-10-18"],["2017-10-11","2017-10-13"],["2017-09-21","2017-09-25"],["2017-09-19","2017-09-20"],["2017-09-15","2017-09-18"],["2017-09-13","2017-09-15"],["2017-08-17","2017-08-21"],["2017-08-16","2017-08-18"],["2017-08-14","2017-08-16"],["2017-08-02","2017-08-04"],["2017-07-20","2017-07-24"],["2017-07-18","2017-07-20"],["2017-06-22","2017-06-26"],["2017-06-20","2017-06-22"],["2017-06-19","2017-06-21"],["2017-06-16","2017-06-19"],["2017-05-18","2017-05-22"],["2017-05-16","2017-05-18"],["2017-05-03","2017-05-05"],["2017-04-21","2017-04-24"],["2017-04-17","2017-04-20"],["2017-03-22","2017-03-27"],["2017-03-21","2017-03-23"],["2017-03-17","2017-03-20"],["2017-02-16","2017-02-21"],["2017-02-13","2017-02-16"],["2017-01-23","2017-01-24"],["2017-01-20","2017-01-23"],["2017-01-17","2017-01-19"]];
const D=86400000,H=3600000;
const fmt=new Intl.DateTimeFormat("en-US",{timeZone:"America/Chicago",timeZoneName:"shortOffset"});
function shift(d){
 const p=fmt.formatToParts(new Date(d+12*H)).find(t=>t.type==="timeZoneName").value;
 return -Number(p.replace("GMT",""));
}
function midnightChicago(utcDay){
 // Probe the offset at 01:00 UTC, before Chicago's local DST switch.
 const p=fmt.formatToParts(new Date(utcDay+H)).find(t=>t.type==="timeZoneName").value;
 return utcDay-Number(p.replace("GMT",""))*H;
}
if(shift(Date.parse("2017-01-03"))!==6||shift(Date.parse("2017-07-03"))!==5)throw Error("DST");
const count={},versions=[];
for(const [notice] of rows){
 const d=Date.parse(notice)+D,c=midnightChicago(d);
 const hours=(c-d)/H;count[hours]=(count[hours]??0)+1;
 const first=Math.ceil(c/D)*D;
 if(first-d!==D)throw Error("UTC join");
 versions.push([d,c]);
}
const arms={};
for(const w of [24,72]){
 const ans={early:0,correct:0,both:0,early_only:0,correct_only:0};
 for(let d=Date.parse("2017-01-01");d<Date.parse("2018-04-01");d+=D){
  const n=versions.some(([x])=>0<=d-x&&d-x<w*H), y=versions.some(([,x])=>0<=d-x&&d-x<w*H);
  ans.early+=n;ans.correct+=y;ans.both+=n&&y;ans.early_only+=n&&!y;ans.correct_only+=y&&!n;
 }
 arms[w]=ans;
}
console.log(JSON.stringify({notices:versions.length,hours_early:count,utc_daily_indices_early_by_one:versions.length,masks:arms},null,2));