// Run with Node.js. Total market IATA report tables, two 2021 vintages.
const input=[
 {period:'2021-09-30',date:'2021-11-02',load:55.3, pre:[9.1,-8.9,9.1], year:[15.1,18.1,-1.5]},
 {period:'2021-10-31',date:'2021-12-01',load:56.1, pre:[9.4,-7.2,8.5], year:[13.5,15.6,-1.0]}
];
function row(o,key){
  const [booked,capacity,loadGap]=o[key];
  const baseByDifference=o.load-loadGap;
  const baseByTraffic=o.load*(1+capacity/100)/(1+booked/100);
  if(Math.abs(baseByDifference-baseByTraffic)>.12)throw Error('rounding mismatch');
  return {booked,capacity,loadGap,baseByDifference,baseByTraffic,roundingResidual:baseByTraffic-baseByDifference};
}
function run(){
  const editions=input.map(o=>({period:o.period,date:o.date,lag:(Date.parse(o.date)-Date.parse(o.period))/86400000,
   load:o.load,base2019:row(o,'pre'),base2020:row(o,'year')}));
  const [a,b]=editions;
  const diff=(k,j)=>b[k][j]-a[k][j];
  return {editions,changes_points:{raw_load:b.load-a.load,seasonally_adjusted_monthly_load_reported:-.7,
     gap_vs_2019:diff('base2019','loadGap'),gap_vs_2020:diff('base2020','loadGap'),
     cargo_growth_vs_2019:diff('base2019','booked'),cargo_growth_vs_2020:diff('base2020','booked')}};
}
console.log(JSON.stringify(run(),null,2));
