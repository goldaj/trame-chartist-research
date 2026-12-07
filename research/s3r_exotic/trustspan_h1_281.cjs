// Run with Node.js. Extracted public SEC fields, no market inputs.
const rows=[
  {
    "period": "2021-06-30",
    "accepted_et": "2021-08-06T08:43:45-04:00",
    "quarter_issued": 0,
    "year_to_date_issued": 53463500,
    "quarter_open": 692370100,
    "quarter_close": 692370100,
    "index": "https://www.sec.gov/Archives/edgar/data/1588489/000156459021041930/0001564590-21-041930-index.htm",
    "filing": "https://www.sec.gov/Archives/edgar/data/1588489/000156459021041930/gbtc-10q_20210630.htm"
  },
  {
    "period": "2021-09-30",
    "accepted_et": "2021-11-05T08:26:19-04:00",
    "quarter_issued": 0,
    "year_to_date_issued": 53463500,
    "quarter_open": 692370100,
    "quarter_close": 692370100,
    "index": "https://www.sec.gov/Archives/edgar/data/1588489/000156459021054757/0001564590-21-054757-index.htm",
    "filing": "https://www.sec.gov/Archives/edgar/data/1588489/000156459021054757/gbtc-10q_20210930.htm"
  }
];
const reconcile=(rows)=>{let open=692370100, prior=53463500;return rows.map(r=>{const accepted=new Date(r.accepted_et);if(!Number.isFinite(+accepted)||+accepted<=Date.parse(r.period)||open!==r.quarter_open||r.quarter_close-open!==r.quarter_issued||r.year_to_date_issued!==prior+r.quarter_issued)throw Error("broken ledger");prior=r.year_to_date_issued;open=r.quarter_close;return {...r,accepted_utc:accepted.toISOString()}})};
let fails=false;try{reconcile([rows[0],{...rows[1],quarter_issued:1}]);}catch{fails=true;}
if(!fails||JSON.stringify(reconcile(rows))!==JSON.stringify(reconcile(rows)))throw Error("fixture");
console.log(JSON.stringify({protocol:"c7fccb1c0283eae557869ced862a669918099e2e",rows:reconcile(rows)},null,2));
