import assert from "node:assert/strict";
const H=3600000,DAY=24*H,t=s=>Date.parse(s);
const fri=t("2021-11-26T00:00:00Z");
const early=fri+18*H,sat=fri+DAY+18*H,mon=fri+3*DAY+21*H;
function targets(sessions,origin){
 const next=sessions.find(x=>x>origin);
 return {calendar:sessions.includes(origin+DAY)?origin+DAY:null,session:next??null};
}
function feature(rows,origin,maxAge){
 const ready=rows.filter(r=>r.observed<origin&&r.known!==null&&r.known<origin&&origin-r.observed<=maxAge);
 if(ready.length)return ready.sort((a,b)=>b.observed-a.observed||b.known-a.known)[0].state;
 return null;
}
const entries=[
 {observed:early,known:early+H,state:"early-close"},
 {observed:sat,known:null,state:"never-assume"},
 {observed:sat,known:mon,state:"exact-origin"},
 {observed:early,known:mon+H,state:"late-revision"},
];
assert.deepEqual(targets([early,mon],early),{calendar:null,session:mon});
assert.equal(mon-early,75*H);
assert.equal(feature(entries,mon,96*H),"early-close");
assert.equal(feature(entries,mon,72*H),null);
assert.equal(feature(entries,mon+1,96*H),"exact-origin");
assert.equal(feature(entries.filter(x=>x.known!==null&&x.known<mon),mon,96*H),feature(entries,mon,96*H));
assert.equal(feature([{observed:sat,known:null,state:"unknown"}],mon,96*H),null);
assert.equal(entries.filter(x=>x.observed<mon).sort((a,b)=>b.observed-a.observed)[0].state,"never-assume");
console.log(JSON.stringify({fixture:"friday-early-close",gap_h:(mon-early)/H,calendar_target:null,next_session_target:true,reject_unknown_or_same_instant:true,reject_stale:true,no_future_rewrite:true,no_case_labels:true},null,2));
