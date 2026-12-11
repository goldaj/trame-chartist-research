const FILES=[
  "results/experiments/20261211_world_kc_labor_2014_vintages/metrics.json",
  "results/experiments/20261211_world_kc_labor_2015_q1_vintages/first_values.json",
  "results/experiments/20261211_world_kc_labor_2015_q2_vintages/first_values.json",
  "results/experiments/20261211_world_kc_labor_2015_q3_vintages/first_values.json",
  "results/experiments/20261211_world_kc_labor_2015_q4_vintages/first_values.json",
  "results/experiments/20261211_world_kc_labor_2016_q1_vintages/first_values.json",
  "results/experiments/20261211_world_kc_labor_2016_q2_vintages/first_values.json",
  "results/experiments/20261211_world_kc_labor_2016_q3_vintages/first_values.json",
  "results/experiments/20261211_world_kc_labor_2016_q4_vintages/first_values.json"
];
function run(lists) {
  const H=3600000,D=24*H,utc=x=>Date.parse(x+"T00:00:00Z");
  const chicago=new Intl.DateTimeFormat("en-CA",{timeZone:"America/Chicago",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",hourCycle:"h23"});
  function gate(day){
    let u=utc(day)+D;
    for(let d of [5,6]){
      let h=Object.fromEntries(chicago.formatToParts(new Date(u+d*H)).map(x=>[x.type,x.value])).hour;
      if(h==="00")return u+d*H;
    }
    throw Error("local midnight");
  }
  let rows=lists.flat().sort((x,y)=>x.release.localeCompare(y.release));
  if(rows.length!==29||new Set(rows.map(r=>r.release)).size!==29)throw Error("coverage");
  let cut=rows.map(r=>gate(r.release)), end=rows.map(r=>{let u=new Date(utc(r.latest_observation+"-01"));u.setUTCMonth(u.getUTCMonth()+1);return +u;});
  let lag=cut.map((t,i)=>(t-end[i])/H),k=-1,l=-1;
  let m={hours:0,days:0,qualified_hours:0,qualified_days:0,naive_newer_hours:0,naive_newer_days:0,up_levels:0,down_levels:0,up_momentum:0,down_momentum:0,level_flips:[],momentum_flips:[]};
  rows.slice(1).forEach((r,i)=>{
    const a=rows[i];if(Math.sign(a.level)!==Math.sign(r.level))m.level_flips.push(r.release);if(Math.sign(a.momentum)!==Math.sign(r.momentum))m.momentum_flips.push(r.release);m[r.level>a.level?"up_levels":"down_levels"]++;m[r.momentum>a.momentum?"up_momentum":"down_momentum"]++;
  });
  for(let t=utc("2014-07-01"); t<utc("2017-01-01"); t+=H){
    while(k+1<cut.length&&cut[k+1]<=t)k++;
    while(l+1<end.length&&end[l+1]<=t)l++;
    if(k>=0&&cut[k]>t)throw Error("future");
    const midnight=t%D===0;
    m.hours++;m.days+=+midnight;
    const legal=k>=0&&t-cut[k]<45*D;
    m.qualified_hours+=+legal;m.qualified_days+=+(midnight&&legal);
    m.naive_newer_hours+=+(l>k);m.naive_newer_days+=+(midnight&&l>k);
  }
  return {...m,editions:rows.length,min_lag_hours:Math.min(...lag),max_lag_hours:Math.max(...lag),first_safe:new Date(cut[0]).toISOString(),last_safe:new Date(cut.at(-1)).toISOString(),last_source:rows.at(-1).release};
}
if(typeof process!=="undefined"){
  const fs=require("node:fs");
  console.log(JSON.stringify(run(FILES.map(p=>JSON.parse(fs.readFileSync(p,"utf8")))),null,2));
}
