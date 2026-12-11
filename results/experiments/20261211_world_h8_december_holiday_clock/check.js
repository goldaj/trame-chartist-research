const days=[['2020-12-25','2020-12-28'],['2021-01-01','2020-12-31']];
const data=days.map(([weekly,actual])=>{
 const t=d=>new Date(d+'T16:15:00-05:00');const x=t(weekly),y=t(actual);
 const m2=new Date(actual+'T16:30:00-05:00');
 const first=x=>new Date(Math.ceil(+x/3600000)*3600000).toISOString();
 return {weekly,actual,delta_h:(y-x)/3600000,expected:y.toISOString(),fresh_hour:first(y),same_hour_h6:first(y)===first(m2)};
});
if(data.map(x=>x.delta_h).join()!=='72,-24'||!data.every(x=>x.same_hour_h6))throw Error('clock');console.log(JSON.stringify(data));