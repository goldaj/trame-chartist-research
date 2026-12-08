/* H1-697: observation hour and knowledge time are different concepts. */
const days=["2019-08-13","2021-02-15","2021-02-17"];
function offset(d,zone){
 const fmt=new Intl.DateTimeFormat("en-US",{timeZone:zone,timeZoneName:"longOffset"});
 return Number(fmt.formatToParts(new Date(d+"T16:00:00Z")).find(x=>x.type==="timeZoneName").value.match(/([+-]\d\d):00/)[1]);
}
function delta(forecast,actual,imputed){
 return typeof actual!=="number"||imputed?null:(actual-forecast)/forecast;
}
function audit(){
 return days.map(date=>({date,tz_offset_if_central_local:offset(date,"America/Chicago"),
   eastern_offset:offset(date,"America/New_York"),first_print_forecast_and_measurement:null,fit_eligible:false}));
}
const rows=audit();
if(rows[0].tz_offset_if_central_local!==-5||rows[1].tz_offset_if_central_local!==-6||
  delta(100,100,false)!==0||delta(100,100,true)!==null||delta(100,null,false)!==null||
  JSON.stringify(rows)!==JSON.stringify(audit()))throw Error("Fixture");
console.log(JSON.stringify({protocol:"34cad15634363399bae542194d166a8bf0c2851b",n:3,n_qualified_pairs:0,rows,
 typical_demand_delay_after_hour_h:1,typical_forecast_visible_by_eastern:"11:00",
 retrospective_note_utc_date:"2021-02-19",btc_fit:false},null,2));
