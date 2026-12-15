// Run with Node.js. Fed G.19 seasonally adjusted totals, units USD billion.
const names=['total','revolving','nonrevolving'];
const n={aug:[4337.5,1000.5,3336.9],sep:[4367.4,1010.4,3357.0],flow:[359.0,118.0,240.9],rate:[8.3,11.8,7.2]};
const d={aug:[4336.2,1001.1,3335.1],sep:[4364.0,1010.9,3353.1],flow:[333.9,117.1,216.7],rate:[7.7,11.7,6.5],
         oct:[4380.9,1017.4,3363.4],octflow:[202.8,79.0,123.8],octrates:[4.6,7.8,3.7]};
const lag=(a,b)=>(Date.parse(b)-Date.parse(a))/86400000;
function run(){
  const o={};
  for(let i=0;i<names.length;i++){
    const prevMonthly=n.flow[i]/12, republishedMonthly=d.flow[i]/12;
    const o0=n.sep[i]-n.aug[i],o1=d.sep[i]-d.aug[i],mixed=d.sep[i]-n.aug[i];
    const residual=[o0-prevMonthly,o1-republishedMonthly,d.oct[i]-d.sep[i]-d.octflow[i]/12];
    if(Math.max(...residual.map(Math.abs))>.12)throw Error('reconciliation beyond rounding');
    o[names[i]]={september_stock_revision:d.sep[i]-n.sep[i],september_rate_revision_pp:d.rate[i]-n.rate[i],
      original_sep_flow_monthly:prevMonthly,revised_sep_flow_monthly:republishedMonthly,
      oct_flow_monthly:d.octflow[i]/12, same_issue_stock_differences:[o0,o1],mixed_september_stock_difference:mixed,
      residual};
  }
  return {lags:[lag('2021-09-30','2021-11-05'),lag('2021-10-31','2021-12-07')],
    revision_visible_days_after_first:lag('2021-11-05','2021-12-07'),data:o};
}console.log(JSON.stringify(run(),null,2));
