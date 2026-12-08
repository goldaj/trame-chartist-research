/* D1-610: tax dates are verified; report availability is not. */
const days=[
 ["2017-04-18","2017-04-19","irs-ir-2017-01"],
 ["2020-07-15","2020-07-16","irs-2020-18"],
 ["2021-05-17","2021-05-18","irs-2021-21"]
];
function report(){
 return days.map(([operation,following_weekday,irs])=>{
  const diff=(Date.parse(following_weekday)-Date.parse(operation))/86400000;
  if(diff!==1||[0,6].includes(new Date(following_weekday).getUTCDay()))throw Error("Bad witness calendar");
  return {operation,irs,following_weekday_witness:following_weekday,verified_original_pdf:false,
   first_received_at:null,cash_open_mn:null,cash_close_mn:null,withheld_mn:null,not_withheld_mn:null};
 });
}
const r=report();
if(JSON.stringify(r)!==JSON.stringify(report())||r.some(d=>d.verified_original_pdf))throw Error("Fixture");
console.log(JSON.stringify({protocol:"0e130f811bfe2043dea214c32b4e3ecb6821248d",n:3,verified_irs_deadlines:3,verified_vintage_pairs:0,
 expected_source_mapping:{cash:"Table I",tax_not_withheld:"Table II Today",tax_withheld:"Table IV Today"},
 rows:r,btc_fit:false},null,2));
