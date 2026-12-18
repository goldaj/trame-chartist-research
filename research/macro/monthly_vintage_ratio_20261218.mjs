// Synthetic monthly feature tests: node research/macro/monthly_vintage_ratio_20261218.mjs
import assert from "node:assert/strict";
import {asOf} from "./point_in_time_join_20261218.mjs";

const day = 86400000;
function yearMonth(key) {
  if (!/^[1-9]\d{3}-(0[1-9]|1[0-2])$/.test(key)) throw Error("Invalid observation month");
  return key.split("-").map(Number);
}
function monthEnd(key) {
  const [y,m] = yearMonth(key);
  return new Date(Date.UTC(y,m,1)).toISOString().replace(".000Z","Z");
}
export function annualChange(rows, origin, series, limitDays=45) {
  if (!Number.isFinite(limitDays) || limitDays < 0) throw Error("Invalid age limit");
  const history=rows.filter(p=>p.series===series && p.kind==="observation");
  for (const p of history) if (monthEnd(p.key)!==p.effectiveEnd) throw Error("Month/end mismatch");
  const bucket=asOf(history,origin), snapshots=[...bucket.values()];
  if (!snapshots.length) return {state:"unreleased"};
  snapshots.sort((a,b)=>a.key.localeCompare(b.key));
  const recent=snapshots.at(-1);
  const oldKey=String(yearMonth(recent.key)[0]-1).padStart(4,"0")+recent.key.slice(4);
  const old=bucket.get(JSON.stringify([series,oldKey,"observation"]));
  const observationAgeDays=(Date.parse(origin)-Date.parse(recent.effectiveEnd))/day;
  const meta={month:recent.key,observationAgeDays,revisionAgeHours:recent.ageHours};
  if (recent.value===null) return {state:"withdrawn",...meta};
  if (observationAgeDays>limitDays) return {state:"stale",...meta};
  if (!old || old.value===null) return {state:"missing-exact-base",...meta};
  if (!Number.isFinite(old.value)||!Number.isFinite(recent.value)||old.value<=0)
    return {state:"invalid-value",...meta};
  return {state:"ok",pct:100*(recent.value/old.value-1),baseMonth:old.key,...meta};
}
function obs(key,value,firstSeen,sequence=1) {
  return {series:"synthetic",key,kind:"observation",value,sequence,effectiveEnd:monthEnd(key),
          firstSeen,notBefore:firstSeen};
}
const current=obs("2021-01",110,"2021-02-15T00:00:00Z");
const base=obs("2020-01",100,"2020-02-16T00:00:00Z");
const nextOlder=obs("2019-12",100,"2020-01-16T00:00:00Z");
const oldRevision=obs("2020-01",80,"2021-02-16T00:00:00Z",2);
const withdrawal=obs("2021-01",null,"2021-02-18T00:00:00Z",2);
const reissue=obs("2021-01",120,"2021-02-19T00:00:00Z",3);
const late=obs("2021-01",110,"2021-03-26T00:00:00Z",2);
const before="2021-02-14T23:59:59Z", now="2021-02-15T00:00:00Z", after="2021-02-17T00:00:00Z";
const f=(rs,t)=>annualChange(rs,t,"synthetic");
assert.equal(f([current],before).state,"unreleased");
assert.equal(f([current,base,oldRevision],now).pct.toFixed(3),"10.000");
assert.equal(f([current,base,oldRevision],after).pct.toFixed(3),"37.500");
assert.equal(f([current,nextOlder],now).state,"missing-exact-base");
assert.equal(f([current,{...base,kind:"forecast"}],now).state,"missing-exact-base");
assert.equal(f([current,{...base,value:0}],now).state,"invalid-value");
assert.equal(f([base,current,withdrawal],"2021-02-18T00:00:00Z").state,"withdrawn");
assert.equal(f([base,withdrawal,reissue],"2021-02-19T00:00:00Z").pct.toFixed(3),"20.000");
const stale=f([base,current,late],"2021-03-26T00:00:00Z");
assert.deepEqual([stale.state,stale.revisionAgeHours,stale.observationAgeDays],["stale",0,53]);
assert.equal(f([base,current],"2021-03-18T00:00:00Z").state,"ok");
assert.equal(f([base,current],"2021-03-18T00:00:01Z").state,"stale");
assert.throws(()=>f([{...current,effectiveEnd:"2021-02-01T10:00:00Z"}],now),/Mismatch/i);
assert.throws(()=>f([base,current],"2022-01-01T00:00:00Z"),/Reserve/);
console.log("PASS: 13 monthly exact-base, freshness, missingness and as-of checks");
