// Run: node research/macro/point_in_time_join_20261218.mjs
// Synthetic research harness. Never treat a nominal timestamp as a receipt.
import assert from "node:assert/strict";
const cutoff = Date.parse("2022-01-01T00:00:00Z");
function instant(value) {
  if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/.test(value)) {
    throw Error("Use an explicit UTC second");
  }
  const time = Date.parse(value);
  if (!Number.isFinite(time) || new Date(time).toISOString() !== value.replace("Z",".000Z")) {
    throw Error("Invalid UTC timestamp");
  }
  return time;
}
export function availableAt(p) {
  if (p.firstSeen === null) return null;
  if (!Number.isSafeInteger(p.sequence) || p.sequence < 0) throw Error("Nonnegative publisher revision sequence required");
  if (p.kind !== "observation" && p.kind !== "forecast") throw Error("Unknown payload kind");
  const t = Math.max(instant(p.firstSeen), instant(p.notBefore),
                     p.kind === "observation" ? instant(p.effectiveEnd) : -Infinity);
  return t >= cutoff ? null : t;
}
export function asOf(rows, utc) {
  const origin = instant(utc);
  if (origin >= cutoff) throw Error("Reserve is not available in this harness");
  const best = new Map(), versions = new Map();
  for (const p of rows) {
    const t = availableAt(p);
    if (t === null || t > origin) continue;
    const key = JSON.stringify([p.series,p.key,p.kind]);
    const vkey = JSON.stringify([key,p.sequence]);
    if (versions.has(vkey) && versions.get(vkey) !== p.value) throw Error("Inconsistent publisher version");
    versions.set(vkey,p.value);
    const old = best.get(key);
    if (!old || p.sequence > old.sequence || (p.sequence === old.sequence && t < old.available)) {
      best.set(key,{...p,available:t,ageHours:(origin-t)/3600000});
    }
  }
  return best;
}
const p={series:"cash",key:"2021-01-14",kind:"observation",sequence:1,value:8,
 effectiveEnd:"2021-01-14T20:01:00Z",notBefore:"2021-01-15T00:15:00Z",firstSeen:"2021-01-15T00:10:00Z"};
const months={
 pre:"2021-01-15T00:00:00Z", edge:"2021-01-15T00:15:00Z", after:"2021-01-15T03:00:00Z"
};
const get=(rows,o,key=p.key,kind="observation")=>asOf(rows,o).get(JSON.stringify([p.series,key,kind]));
assert.equal(get([p],months.pre),undefined); // embargo clock activates strictly after nominal midnight
assert.equal(get([p],months.edge).value,8); // exact equality allowed when receipt is known
assert.equal(get([{...p,firstSeen:null}],months.after),undefined); // unknown is not a zero
const revised={...p,sequence:2,value:9,firstSeen:"2021-01-15T01:00:00Z"};
const stale={...p,firstSeen:"2021-01-15T02:00:00Z"};
assert.equal(get([stale,revised],months.after).value,9); // late old snapshot must not overwrite
assert.equal(get([p,revised],months.edge).value,8);
assert.equal(get([p,revised],months.after).ageHours,2);
assert.throws(()=>get([p,{...stale,value:0}],months.after),/Inconsistent/);
assert.throws(()=>get([p],"2021-01-15T03:00:00"),/UTC/);
assert.throws(()=>get([p],"2021-02-31T03:00:00Z"),/Invalid/);
assert.throws(()=>get([p],"2022-01-01T00:00:00Z"),/Reserve/);
const f={...p,key:"2021Q4",kind:"forecast",effectiveEnd:"2021-12-31T00:00:00Z"};
assert.equal(get([f],months.edge,"2021Q4","forecast").value,8);
const obs={...p,effectiveEnd:"2021-12-31T00:00:00Z"};
assert.equal(get([obs],months.edge),undefined);
const tooLate={...p,firstSeen:"2022-01-01T00:00:00Z"};
assert.equal(availableAt(tooLate),null);
console.log("PASS: 13 synthetic as-of, revision, receipt, and holdout checks");
