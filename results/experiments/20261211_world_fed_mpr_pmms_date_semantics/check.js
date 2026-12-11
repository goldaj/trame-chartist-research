const rows=[['2015-12-23','2015-12-24',396],['2015-12-30','2015-12-31',401],['2016-01-13','2016-01-14',392]];
function audit(){return rows.map(([chart,release,bp])=>({chart,release,bp,chart_day:new Date(chart).getUTCDay(),release_day:new Date(release).getUTCDay(),offset_hours_of_date_gates:(Date.parse(release)-Date.parse(chart))/3600000, released_assumed_hour:null}));}
console.log(JSON.stringify(audit(),null,2));
