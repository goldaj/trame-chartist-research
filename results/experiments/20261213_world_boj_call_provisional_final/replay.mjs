const H=3600000, D=24*H;
const utc=(date,time)=>Date.parse(date+"T"+time+":00+09:00");
const nearest=(x,k)=>new Date((Math.floor((x+H)/k)+1)*k).toISOString();
const day="2016-02-17", p=utc(day,"17:15"), f=utc("2016-02-18","10:00");
const values={"2016-02-16":0.001,"2016-02-17":-0.002,"2016-02-18":-0.009};
const metrics={report_delay_minutes:(f-p)/60000,rate_percent_retrospective:values,
  provisional:{nominal:new Date(p).toISOString(),h1:nearest(p,H),j1:nearest(p,D)},
  final:{nominal:new Date(f).toISOString(),h1:nearest(f,H),j1:nearest(f,D)}};
console.log(JSON.stringify(metrics,null,2));
