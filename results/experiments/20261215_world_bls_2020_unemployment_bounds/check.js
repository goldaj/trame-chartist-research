// Node.js. The upper figures are scenario values, not corrected statistics.
const may={sa:13.3,raw:13,scenario:16.1,release:"2020-06-05T12:30:00Z"};
const june={sa:11.1,raw:11.2,scenario:12.4,release:"2020-07-02T12:30:00Z"};
const round=x=>Math.round(x*10)/10;
const lo=round(june.raw-may.scenario),hi=round(june.scenario-may.raw);
const out={may,june,saDiff:round(june.sa-may.sa),rawDiff:round(june.raw-may.raw),rawScenarioBounds:[lo,hi],
  robustNegative:hi<0,earliestFullH1UTC:[may,june].map(({release})=>new Date(Math.ceil(Date.parse(release)/3600000)*3600000).toISOString())};
if(hi!==-.6||lo!==-4.9)throw Error("fixture");
console.log(JSON.stringify(out,null,2));
