const min=60_000,hour=60*min,day=24*hour,at=s=>Date.parse(s),iso=t=>new Date(t).toISOString();
const meet=at("2016-01-29T12:31:00+09:00"), announcement=at("2016-01-29T12:38:00+09:00");
const minutes=at("2016-03-18T08:50:00+09:00");
const utcMidnight=Math.floor(announcement/day)*day;
const next=(value,step)=>(Math.floor(value/step)+1)*step;
const result={announced_utc:iso(announcement),meeting_end_lead_min:(announcement-meet)/min,
  wrong_utc_date_lead_min:(announcement-utcMidnight)/min,
  first_h1_origin:iso(next(announcement,hour)),first_d1_origin:iso(next(announcement,day)),
  minutes_embargo_utc:iso(minutes),minutes_embargo_lag_min:(minutes-announcement)/min,
  first_h1_after_minutes:iso(next(minutes,hour)),first_d1_after_minutes:iso(next(minutes,day))};
if(result.meeting_end_lead_min!==7||!(announcement<minutes))throw Error("chronology");
console.log(JSON.stringify(result,null,2));
