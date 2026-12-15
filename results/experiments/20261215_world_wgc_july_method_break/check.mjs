const lag=(a,b)=>(Date.parse(b)-Date.parse(a))/86400000;
const extra=lag("2021-06-30","2021-07-23"),r=+(3624-3628-2.9).toFixed(1);
if(extra!==23||r!==-6.9)throw Error('fixture');
console.log(JSON.stringify({june_lag_calendar_days:extra,days_too_early_at_7:extra-7,published_stock_delta_minus_flow_tonnes:r,after_2021:Date.parse("2022-01-07")>=Date.parse("2022-01-01")},null,2));
