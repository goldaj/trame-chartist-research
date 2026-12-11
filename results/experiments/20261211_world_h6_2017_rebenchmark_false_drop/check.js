const old=[13152.9,13222.6,13267.8,13306.8,13421.6].slice(1), reissued=[13152.1,13205.7,13259.6,13350.8], fresh=[13168.9,13231.3,13279.4,13315.9];
const pct=(a,b)=>a.map((x,i)=>100*(b[i]/x-1));
const audit=()=>({fields:['13w_SA','4w_SA','week_SA','week_NSA'],old,reissued,fresh,oldRelease:'2017-01-19',newRelease:'2017-01-26T21:30:00Z',revision:pct(old,reissued),freshSameVintage:pct(reissued,fresh),naiveSplice:pct(old,fresh)});

console.log(JSON.stringify(audit(),null,2));
