/* H1-685 — quatre transcriptions Table 1 ; deux dates de vérification calendrier seulement. */
const rows=[
  [
    "2021-11-04",
    "2021-11-03",
    true,
    [
      8530742,
      8536560
    ],
    [
      332,
      332
    ]
  ],
  [
    "2021-11-12",
    "2021-11-10",
    false,
    [
      8558458,
      8624783
    ],
    [
      328,
      328
    ]
  ],
  [
    "2021-11-18",
    "2021-11-17",
    false,
    [
      8626528,
      8636972
    ],
    [
      274,
      265
    ]
  ],
  [
    "2021-11-24",
    null,
    null,
    null,
    null,
    "2021-11-26",
    "2021-11-24",
    true
  ],
  [
    "2016-11-23",
    null,
    null,
    null,
    null,
    "2016-11-25",
    "2016-11-23",
    false
  ],
  [
    "2016-12-01",
    "2016-11-30",
    false,
    [
      4410932,
      4407066
    ],
    [
      1177,
      1340
    ]
  ]
];
const hour=3600000;
const ny=new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",timeZoneName:"longOffset"});
function parse(d){return Date.parse(d+"T00:00:00Z")}
function clock(r,o,a){
 const u=parse(r),w=parse(o);
 if(new Date(w).getUTCDay()!==3||w>=u)throw Error("Observation mercredi invalide");
 const offset=Number(ny.formatToParts(new Date(u+12*hour)).find(x=>x.type==="timeZoneName").value.match(/([+-]\d\d):00/)[1]);
 const boundary=u+(a?16.5-offset:24-offset)*hour;
 const gate=(Math.floor(boundary/hour)+1)*hour;
 const naive=w+(24+21)*hour;
 return {release:r,observation:o,printed_1630_et:a,strict_utc:new Date(gate).toISOString(),sensitivity_utc:a?new Date(gate+hour).toISOString():null,naive_utc:new Date(naive).toISOString(),gate_minus_naive_h:(gate-naive)/hour};
}
function audit(){
 return rows.map(([d,o,a,credit,swaps,r,ro,ra])=>{
   if(!o)return {planned:d,no_verified_archive:true,calendar_witness:clock(r,ro,ra)};
   const out=clock(d,o,a);
   if(!credit.every((v,i)=>v>swaps[i]&&swaps[i]>=0))throw Error("Parts invalides");
   return {...out,weekly_share_bp:10000*swaps[0]/credit[0],wednesday_share_bp:10000*swaps[1]/credit[1]};
 });
}
const result=audit();
if(JSON.stringify(result)!==JSON.stringify(audit()))throw Error("Non déterministe");
if(result[0].gate_minus_naive_h!==0||result[3].calendar_witness.gate_minus_naive_h!==25||result[4].calendar_witness.gate_minus_naive_h!==33)throw Error("Tests horloge");
console.log(JSON.stringify({protocol:"aec8ec5d2b8d49b0e554beec7844e0d818e85674",n_fixed_values:4,n_calendar_only:2,rows:result,btc_fit:false},null,2));
