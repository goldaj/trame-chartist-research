const rows=[
 ["2019-01-17",919,910,960,18],
 ["2019-03-21",578,580,580,17],
 ["2019-05-23",567,600,580,17],
];
const maturity=Date.parse("2029-01-15T00:00:00Z");
const fmt=new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",hour:"numeric",minute:"2-digit",hourCycle:"h23"});
const out=rows.map(([d,auction,previous,sameDay,h])=>{
 const cutoff=d+"T"+h+":00:00Z";
 if(fmt.format(new Date(cutoff))!=="13:00")throw Error("close clock");
 return {auction_date:d, competitive_close_utc:cutoff,
  days_to_maturity:(maturity-Date.parse(d+"T00:00:00Z"))/86400000,
  prior_curve_gap_bp:(auction-previous)/10,
  same_day_curve_gap_bp:(auction-sameDay)/10, sign_flip:(auction-previous)*(auction-sameDay)<0};
});
console.log(JSON.stringify(out,null,2));
