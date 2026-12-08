/* H1-693: three printed decision dates, policy type not realized flows. */
const rows=[
 {date:"2018-07-31",type:"indicative_pace_flexible",etf_indicative_tril:6,jreit_indicative_tril:.09,etf_cap_tril:null,jreit_cap_tril:null,topix_exclusive:false},
 {date:"2020-03-16",type:"temporary_cap_and_indicative_pace",etf_indicative_tril:6,jreit_indicative_tril:.09,etf_cap_tril:12,jreit_cap_tril:.18,topix_exclusive:false},
 {date:"2021-03-19",type:"as_needed_same_cap",etf_indicative_tril:null,jreit_indicative_tril:null,etf_cap_tril:12,jreit_cap_tril:.18,topix_exclusive:true}
];
const H=3600000;
function audit(){
 const out=rows.map(d=>{
   const t=Date.parse(d.date+"T00:00:00+09:00")+24*H;
   return {...d,printed_first_bulletin_jst:null,first_conservative_utc:new Date((Math.floor(t/H)+1)*H).toISOString()};
 });
 return {rows:out,allocation_2018_effective:"2018-08-06",
    topix_dedicated_share_before:2.7/5.7,topix_dedicated_share_after:4.2/5.7};
}
const a=audit();
if(a.rows[0].first_conservative_utc!=="2018-07-31T16:00:00.000Z"||
 a.rows[1].etf_cap_tril!==a.rows[2].etf_cap_tril||a.rows[2].etf_indicative_tril!==null||
 JSON.stringify(a)!==JSON.stringify(audit()))throw Error("Protocol check");
console.log(JSON.stringify({protocol:"09d19cedd8be27dbad5b1fc6a1be641490d83e76",...a,btc_fit:false},null,2));
