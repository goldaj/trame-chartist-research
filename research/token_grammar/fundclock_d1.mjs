/* D1-608: typed evidence, not an archived intraday tape. */
const records=[
 {d:"2020-03-12",published_policy_utc:"13:01",policy_source_date:"2020-03-22",
  eligible_fund_vintage:false,eligible_liquidation_execution:false},
 {d:"2021-05-19",published_policy_utc:null,policy_source_date:null,eligible_fund_vintage:false,eligible_liquidation_execution:false},
 {d:"2021-09-07",published_policy_utc:null,policy_source_date:null,eligible_fund_vintage:false,eligible_liquidation_execution:false}
];
function audit(){
 const high=37836,realized=2606,unrealized=5652,conditional=8482;
 return {records,observed_retro:{dated_article:"2020-03-22",fund_peak_xbt:high,realized_drawdown_xbt:realized,
  unrealized_loss_xbt:unrealized,conditional_mark_drawdown_xbt:conditional,realized_share_of_peak:realized/high,
  peak_less_realized_xbt:high-realized},vintages_eligible:0,liquidations_eligible:0};
}
const a=audit();
if(a.observed_retro.peak_less_realized_xbt!==35230||
 a.records.some(x=>x.eligible_fund_vintage||x.eligible_liquidation_execution)||
 JSON.stringify(a)!==JSON.stringify(audit()))throw Error("Fixture");
console.log(JSON.stringify({protocol:"7bef2f86565d03592cd6157b2e32587ba42ee2f7",...a,btc_fit:false},null,2));
