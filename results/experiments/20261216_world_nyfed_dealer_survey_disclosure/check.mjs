function check(){
const pct={dealer:[220,245,270],participant:[218,230,250]};
const iqr=Object.fromEntries(Object.entries(pct).map(([k,v])=>[k,v[2]-v[0]]));
const fixed={sep:"2021-10-13T14:00:00-04:00",dec:"2022-01-05T14:00:00-05:00"};
const utc=Object.fromEntries(Object.entries(fixed).map(([k,v])=>[k,new Date(v).toISOString()]));
if(utc.sep!=="2021-10-13T18:00:00.000Z"||utc.dec!=="2022-01-05T19:00:00.000Z"||Date.parse(utc.dec)<Date.UTC(2022,0,1))throw Error("clock");
return {measure:"CPI 5-year quoted most likely, basis points",sample:[24,29],respondents_to_question_market_participants:27,median_difference:pct.dealer[1]-pct.participant[1],iqr,public_summary_utc:utc,full_pdf_received_at:null};
}
console.log(JSON.stringify(check(),null,2));
