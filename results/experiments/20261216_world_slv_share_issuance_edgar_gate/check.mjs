const d0=600950000,d1=647700000, registered=746850000;
const fri=Date.parse("2021-02-05T22:51:29Z"), mon=Date.parse("2021-02-08T11:00:00Z");
const h=3600000, d=24*h;
const origins=(a,b,s)=>Math.max(0,Math.ceil(b/s)-Math.ceil(a/s));
const m={shares_pct:100*(d1/d0-1),net_equivalent_baskets:(d1-d0)/50000,
  registered_misread_pct_of_dec_stock:100*(registered/d0-1),
  registered_misread_pct_vs_jan_stock:100*(registered/d1-1),
  early_hour_origins:origins(fri,mon,h),early_utc_day_origins:origins(fri,mon,d)};
if(m.early_hour_origins!==60||m.early_utc_day_origins!==3||m.net_equivalent_baskets!==935)throw Error("clock");
console.log(JSON.stringify(m,null,2));
