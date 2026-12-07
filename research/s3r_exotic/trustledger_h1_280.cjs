// Usage: node research/s3r_exotic/trustledger_h1_280.cjs [path to upstream TRUSTCLOCK sources.json]
const fs=require("node:fs");
const f=(events)=>{
const first=638906600,last=692370100,created=53463500;
if(last-first!==created || events[0].implied_prior_outstanding!==first)throw Error("reconciliation");
let prior=first,matched=0;
for(const a of events){
if(a.implied_prior_outstanding!==prior || a.created+a.implied_prior_outstanding!==a.outstanding || Date.parse(a.convention_not_before)-Date.parse(a.accepted_utc)!==86400000)throw Error("event");
prior=a.outstanding;matched+=a.created;
}
if(last-prior!==created-matched)throw Error("balance");
const accepted="2021-05-07T08:40:58-04:00";const at=new Date(accepted).toISOString();
if(!(Date.parse(at)>Date.parse("2021-03-31")) || at!=="2021-05-07T12:40:58.000Z")throw Error("clock");
return {first,last,created,matched,residual:created-matched,fraction:matched/created,n_events:events.length,q1_accepted_et:accepted,q1_accepted_utc:at,residual_dated:false,trained:false};
};
const a=JSON.parse(fs.readFileSync(process.argv[2]??"results/experiments/20261207_s3r_exotic_trustclock/sources.json","utf8"));
let rejected=false;try{f(a.map((x,i)=>i===1?{...x,created:x.created+1}:x));}catch{rejected=true;}
if(!rejected || JSON.stringify(f(a))!==JSON.stringify(f(a)))throw Error("fixture/replay");
console.log(JSON.stringify({protocol:"08953f39eab99c27e3b5520bff527d6585bbb1a5",...f(a)},null,2));
