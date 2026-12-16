// Offline ALFRED NFCI qualification; no network or market data.
// node qualify_vintages.js DIRECTORY
// DIRECTORY: qualified_days.txt + DATE.csv snapshots from approved sources.
const fs=require("node:fs"), path=require("node:path");
const MS=86400000, STOP="2022-01-01";
const excluded=new Set(["2020-03-18","2020-03-25","2021-09-09","2021-09-15"]);
const iso=s=>/^\d{4}-\d{2}-\d{2}$/.test(s)&&Number.isFinite(Date.parse(s))&&new Date(s).toISOString().slice(0,10)===s;
const shift=(s,k)=>new Date(Date.parse(s)+k*MS).toISOString().slice(0,10);
const april=s=>s.startsWith("2021-04-");
const sign=x=>Math.sign(x);
function parse(text,d){
  const [header,...lines]=text.trim().split(/\r?\n/);
  if(header!=="observation_date,NFCI_"+d.replaceAll("-",""))throw Error("wrong_vintage_header");
  const values=new Map(),seen=new Set();
  for(let line of lines){
    const [day,x,...rest]=line.trim().split(",");
    if(rest.length||!iso(day)||day>d||day>=STOP||seen.has(day))throw Error("invalid_observation_row");
    seen.add(day);
    if(x==="."||x==="")continue;
    if(!/^-?\d+(?:\.\d{1,5})?$/.test(x))throw Error("unexpected_precision_or_value");
    values.set(day,Math.round(Number(x)*1e5));
  }
  const last=[...values.keys()].sort().at(-1);
  if(!last||new Date(last).getUTCDay()!==5)throw Error("missing_latest_friday");
  return {last,values};
}
function run(dates,read){
  if(new Set(dates).size!==dates.length||dates.some(d=>!iso(d)||d>=STOP))throw Error("invalid_release_calendar");
  dates=[...dates].sort();
  const out=[],rejections={};let p=null,priorR=null;
  const reject=why=>{rejections[why]=(rejections[why]??0)+1};
  for(let d of dates){
    let n;try{n=parse(read(d),d)}catch(e){reject(e.code==="ENOENT"?"missing_snapshot":e.message);p=null;priorR=null;continue}
    const start=shift(d,2), end=shift(start,1), prevDay=shift(n.last,-7);
    if(!p||p.last!==prevDay||!n.values.has(prevDay)){
      reject("nonconsecutive_or_missing_prior_week");priorR=null;p={...n,day:d};continue;
    }
    const M=n.values.get(n.last)-n.values.get(prevDay),R=n.values.get(prevDay)-p.values.get(prevDay);
    const validRevision=!april(d)&&!april(p.day);
    if(!validRevision)reject("method_transition");
    else if(d<"2019-01-01"||end>=STOP)reject("outside_origin_or_target_domain");
    else if(excluded.has(d))reject("fixed_source_audit_exclusion");
    else if(priorR===null)reject("missing_causal_delayed_revision");
    else out.push({release:d,origin_utc:start,close_utc:end,bucket:d<"2021-01-01"?"TRAIN":"MONITOR",sign_M:sign(M),sign_R:sign(R),sign_R_lag:sign(priorR)});
    priorR=validRevision?R:null;p={...n,day:d};
  }
  return {calendarRows:dates.length,eligibleRows:out.length,rejections,rows:out};
}
if(require.main===module){
  const dir=process.argv[2];if(!dir)throw Error("give a directory of local vintage snapshots");
  const dates=fs.readFileSync(path.join(dir,"qualified_days.txt"),"utf8").trim().split(/\s+/);
  const out=run(dates,d=>fs.readFileSync(path.join(dir,d+".csv"),"utf8"));console.log(JSON.stringify(out,null,2));
}
module.exports={parse,run};
