/* Inputs double-checked from the date columns of the original Board H.8 HTML,
   Table 2, all commercial banks, seasonally adjusted, billions USD. */
const E=[
 ["2020-05-01",["2020-04-01","2020-04-08","2020-04-15","2020-04-22"],[10755.8,10760.4,10780.6,10837.2],[14281.9,14270,14640.2,14918.6]],
 ["2020-05-08",["2020-04-08","2020-04-15","2020-04-22","2020-04-29"],[10760.5,10781.2,10843.6,10860.9],[14267.9,14638.6,14924.7,15054.2]],
 ["2020-05-15",["2020-04-15","2020-04-22","2020-04-29","2020-05-06"],[10784.9,10848.0,10868.2,10888.2],[14638.4,14924.4,15056.5,15207.1]],
 ["2020-05-22",["2020-04-22","2020-04-29","2020-05-06","2020-05-13"],[10848.0,10868.4,10893.6,10888.8],[14924.4,15056.7,15211.1,15293.4]]
];
function audit(){
 const editions=E.map(([d,w,l,p])=>({release:d,url:`https://www.federalreserve.gov/releases/h8/${d.replaceAll("-","")}/`,rows:w.map((date,i)=>({date,loans:l[i],deposits:p[i],ratio_pct:100*l[i]/p[i]}))}));
 const pairs=[];
 for(let i=1;i<editions.length;i++){
  const [a,b]=editions.slice(i-1,i+1);
  for(const x of a.rows){
   const y=b.rows.find(q=>q.date===x.date);if(!y)continue;
   pairs.push({from:a.release,to:b.release,week:x.date,loan_delta:Math.round(10*(y.loans-x.loans))/10,deposit_delta:Math.round(10*(y.deposits-x.deposits))/10,ratio_delta_pp:y.ratio_pct-x.ratio_pct});
  }
 }
 const latest=editions.map(e=>e.rows.at(-1));if(pairs.length!==9||new Set(latest.map(x=>x.date)).size!==4)throw Error("coverage");
 return {editions,pairs,latest,fit:false,raw_html_available:false};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
