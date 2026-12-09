// H1-811; protocol 1be8740ec28f8f4c3970c08cebf7706e5dac8ba2.
const hour=3600000, date=Date.parse("2020-03-13T00:00:00Z");
const nextHour=t=>Math.floor(t/hour)*hour+hour;
const announced=date+13*hour+60000;
const actual=new Date(nextHour(announced)).toISOString();
if(actual!=="2020-03-13T14:00:00.000Z")throw Error("clock");
const a=[100,93,105],b=[100,102,105];
if(a.at(-1)!==b.at(-1)||Math.min(...a)===Math.min(...b))throw Error("fixture");
console.log(JSON.stringify({reference:"https://www.bitmex.com/blog/bitmex-insurance-fund-your-questions-answered",
   api_status:{stress:403,control:403},api_rows:0,nominal_publication_utc:"13:01",
   chart_daily_labels_utc:"00:00",hypothetical_first_hour_after_nominal_if_same_day:"14:00",
   drawdown_share_of_peak:2606/37836,btc_scores:null},null,2));
