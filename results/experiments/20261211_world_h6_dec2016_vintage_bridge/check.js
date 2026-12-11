const rows=[
 ["2016-12-22","2016-12-05",[13152.8,13241.5,13231.8,13298.3],"2016-12-12",[13166.9,13246.4,13234.1,13321.5]],
 ["2016-12-29","2016-12-12",[13167.0,13246.5,13234.4,13321.7],"2016-12-19",[13181.0,13240.1,13235.7,13344.8]]
];
function audit(){
 const pct=(a,b)=>a.map((v,i)=>100*(b[i]/v-1));
 return {fields:["SA_13w","SA_4w","SA_week","NSA_week"],releases:rows.map(([released,prior_date,prior,end_date,last])=>({released,prior_date,prior,end_date,last,pct:pct(prior,last),min_gate_utc:new Date(Date.parse(released)+29*3600000).toISOString()})),naive_mix_pct:pct(rows[0][4],rows[1][4]),revision_pct:pct(rows[0][4],rows[1][2])};
}
console.log(JSON.stringify(audit(),null,2));
