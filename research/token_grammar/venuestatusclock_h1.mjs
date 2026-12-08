/* H1-687: a retrospective timeline is not a first publication timestamp. */
const HOUR=3600000;
const cases=[
 {date:"2021-01-08",publish:null,retrospective_date:"2021-01-07",start:"10:32",end:"15:36",offset:"-05:00",kind:"retail_api",why:"published_next_day_start_outside_date"},
 {date:"2021-05-19",publish:null,retrospective_date:"2021-05-19",start:"05:50",end:"07:38",offset:"-07:00",kind:"web_mobile_pro_api_market_data",why:"no_timed_bulletin_conflicting_blog_header"},
 {date:"2021-09-07",publish:null,retrospective_date:null,start:null,end:null,offset:null,kind:null,why:"primary_timed_bulletin_not_verified"}
];
function strict(ts){
 if(ts===null)return null;
 const n=Date.parse(ts);
 if(!Number.isFinite(n))throw Error("Invalid UTC timestamp");
 return new Date((Math.floor(n/HOUR)+1)*HOUR).toISOString();
}
function audit(){
 return cases.map(({retrospective_date:d,start,end,offset,publish,...x})=>{
  const convert=v=>d&&v?new Date(d+"T"+v+":00"+offset).toISOString():null;
  return {...x,internal_impact_start_utc:convert(start),internal_impact_end_utc:convert(end),
  first_bulletin_utc:publish,first_strict_h1:strict(publish),delay_sensitivity_h1:publish?strict(new Date(Date.parse(publish)+HOUR).toISOString()):null};
 });
}
const rows=audit();
if(JSON.stringify(rows)!==JSON.stringify(audit())||
 rows[1].internal_impact_start_utc!=="2021-05-19T12:50:00.000Z"||
 strict("2021-05-19T13:00:00Z")!=="2021-05-19T14:00:00.000Z"||rows.some(x=>x.first_strict_h1!==null))throw Error("Clock test");
console.log(JSON.stringify({protocol:"346c4c6a90d7f3ba741d90f1ac7e8783bde44dd1",eligible:0,planned:3,rows,btc_fit:false},null,2));
