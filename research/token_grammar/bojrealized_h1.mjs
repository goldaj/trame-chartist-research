/* H1-694: monthly trade-date figures in published retrospective report. */
const rows=[
 {month:"2018-08",monthly_etf_bn_yen:null,notes:"Daily archive not retrieved; fiscal report only."},
 {month:"2020-03",monthly_etf_bn_yen:1548.4,source_date:"2021-09-09"},
 {month:"2020-04",monthly_etf_bn_yen:1227.2,source_date:"2021-09-09"},
 {month:"2021-03",monthly_etf_bn_yen:null,month_end_holdings_tril_yen:35.9,source_date:"2021-09-09"}
];
function audit(){
 const monthRatio=rows[2].monthly_etf_bn_yen/rows[1].monthly_etf_bn_yen-1;
 const gap=(Date.parse("2021-04-01")-Date.parse("2021-03-19"))/86400000;
 return {rows,monthly_change_2020_april_vs_march:monthRatio,decision:"2021-03-19",operational_outline:"2021-03-23",
     first_effective_day:"2021-04-01",decision_effective_gap_days:gap,first_print_daily_hours_verified:0};
}
const a=audit();
if(a.decision_effective_gap_days!==13||Math.round(10000*a.monthly_change_2020_april_vs_march)!==-2074||
JSON.stringify(a)!==JSON.stringify(audit()))throw Error("Fixture");
console.log(JSON.stringify({protocol:"47fe2a70233d9b7eed214fb9d4aae17e1a2c936d",...a,btc_fit:false},null,2));
