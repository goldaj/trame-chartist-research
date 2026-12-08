/* D1-606: do not infer a holiday publication hour from a general schedule. */
const days=[
  {
    "release": "2018-12-28",
    "week_end": "2018-12-21",
    "preceding_edition": "2018-12-19",
    "qualified_eastern": null
  },
  {
    "release": "2019-01-04",
    "week_end": "2018-12-28",
    "preceding_edition": "2018-12-28",
    "qualified_eastern": null
  },
  {
    "release": "2019-12-27",
    "week_end": "2019-12-20",
    "preceding_edition": "2019-12-18",
    "qualified_eastern": null
  },
  {
    "release": "2020-01-03",
    "week_end": "2019-12-27",
    "preceding_edition": "2019-12-27",
    "qualified_eastern": null
  },
  {
    "release": "2021-01-22",
    "week_end": "2021-01-15",
    "preceding_edition": "2021-01-13",
    "qualified_eastern": null
  }
];
const D=86400000,H=3600000;
function map(){
 return days.map(x=>{
  const n=Date.parse(x.release);
  if(new Date(n).getUTCDay()!==5||n-Date.parse(x.week_end)!==7*D||x.preceding_edition>=x.release)throw Error("Calendar");
  const conservative=(Math.floor((n+D+6*H)/D)+1)*D;
  const naive=(Math.floor((n-D+6*H)/D)+1)*D;
  const iso=t=>new Date(t).toISOString();
  return {...x,qualified_timed_origin:null,timed_plus_one_hour:null,
   conservative_origin:iso(conservative),same_rule_naive_wednesday:iso(naive),
   days_early_with_naive:(conservative-naive)/D};
 });
}
const r=map();
if(r.some(x=>x.days_early_with_naive!==2)||r[4].conservative_origin!=="2021-01-24T00:00:00.000Z"||
 JSON.stringify(r)!==JSON.stringify(map()))throw Error("Conservative clock");
console.log(JSON.stringify({protocol:"5527647226b128f0649bc44f8c4ae12af7f9ddcd",n:5,n_timed:0,rows:r,btc_fit:false},null,2));
