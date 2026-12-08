/* D1-604: calendar via official index; nine PDFs verified via linked render. */
import { readFileSync } from "node:fs";
const deltaRows={
  "2017-07-06": [
    [
      "502.9",
      "509.2",
      "-6.3"
    ],
    [
      "237.3",
      "241.0",
      "-3.7"
    ]
  ],
  "2018-07-05": [
    [
      "417.9",
      "416.6",
      "1.2"
    ],
    [
      "239.7",
      "241.2",
      "-1.5"
    ]
  ],
  "2019-07-03": [
    [
      "468.5",
      "469.6",
      "-1.1"
    ],
    [
      "230.6",
      "232.2",
      "-1.6"
    ]
  ],
  "2020-07-01": [
    [
      "533.5",
      "540.7",
      "-7.2"
    ],
    [
      "256.5",
      "255.3",
      "1.2"
    ]
  ],
  "2021-07-08": [
    [
      "445.5",
      "452.3",
      "-6.9"
    ],
    [
      "235.5",
      "241.6",
      "-6.1"
    ]
  ],
  "2017-12-13": [
    [
      "443.0",
      "448.1",
      "-5.1"
    ],
    [
      "226.5",
      "220.9",
      "5.7"
    ]
  ],
  "2020-04-01": [
    [
      "469.2",
      "455.4",
      "13.8"
    ],
    [
      "246.8",
      "239.3",
      "7.5"
    ]
  ],
  "2020-04-22": [
    [
      "518.6",
      "503.6",
      "15.0"
    ],
    [
      "263.2",
      "262.2",
      "1.0"
    ]
  ],
  "2021-01-22": [
    [
      "486.6",
      "482.2",
      "4.4"
    ],
    [
      "245.2",
      "245.5",
      "-0.3"
    ]
  ]
};
const day=86400000;
function audit(cal){
 const ids=new Map(cal);
 if(cal.length!==261||ids.size!==261||new Set(ids.values()).size!==261)throw Error("Coverage");
 const years={},weekday={},observationDelay={};
 for(const [d,o] of cal){
   const year=+d.slice(0,4);const wait=(Date.parse(d)-Date.parse(o))/day;
   if(year<2017||year>2021||![5,6,7].includes(wait)||new Date(o).getUTCDay()!==5)throw Error("Invalid date " + d);
   years[year]=(years[year]||0)+1;
   const wd=new Date(d).getUTCDay();weekday[wd]=(weekday[wd]||0)+1;
   observationDelay[wait]=(observationDelay[wait]||0)+1;
 }
 const rows=Object.entries(deltaRows).sort().map(([d,row])=>{
   const parse=x=>x.map(v=>Number(v.replaceAll(",","")));
   const [[a,b,c],[g,h,j]]=row.map(parse);
   const id=ids.get(d);if(!id||![a,b,c,g,h,j].every(Number.isFinite))throw Error("Bad print "+d);
   const iso=new Date(Date.parse(d)+2*day).toISOString();
   return {d,week_end:id,first_strict_d1_utc:iso,crude_delta:c,gasoline_delta:j,
     crude_delta_from_rounded_levels:Math.round((a-b)*10)/10,gasoline_delta_from_rounded_levels:Math.round((g-h)*10)/10,
     sign:[c,j].map(v=>v>0?"+":v<0?"-":"0").join("")};
 });
 const signs={};for(const x of rows)signs[x.sign]=(signs[x.sign]||0)+1;
 return {years,weekday,observationDelay,friday_releases:cal.filter(([d])=>new Date(d).getUTCDay()===5).map(x=>x[0]),
  rows,sign_counts_in_sample_only:signs,verified_pairs:rows.length,unverified_pairs:cal.length-rows.length};
}
const c=JSON.parse(readFileSync(process.argv[2],"utf8"));
const result=audit(c);
if(JSON.stringify(result)!==JSON.stringify(audit(c))||result.verified_pairs!==9||
 result.rows.find(r=>r.d==="2021-01-22").first_strict_d1_utc!=="2021-01-24T00:00:00.000Z"||
 result.rows.find(r=>r.d==="2018-07-05").crude_delta!==1.2)throw Error("Fixture");
console.log(JSON.stringify({protocol:"13be75fe4d6daacc9d54de0fb5783b50c7bfaf72",...result,propane_vintage_fixture_20200327:[64.7,59.134],btc_fit:false},null,2));
