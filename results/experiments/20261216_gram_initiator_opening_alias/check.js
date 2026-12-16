const assert = require('node:assert/strict');
const n = 4;
const context = Array.from({length: 8}, (_, i) => {
  const b = (i >> 1) & 1, s = i & 1, a = i >> 2;
  return {a, d: b + s - 1, o: a ? -s : b};
});
function keys(path) {
  const rows = path.map(x => context[x]);
  const a = rows.map(x => x.a).join('');
  const d = rows.map(x => x.d);
  return [a, JSON.stringify([a,d.reduce((x,y) => x+y,0)]),
    JSON.stringify([a,[...d].sort()]), JSON.stringify([a,d]),
    JSON.stringify(rows.map(x => [x.a,x.d,x.o]))];
}
const maps = Array.from({length:5},() => new Map());
const all = Array.from({length:8**n}, (_, i) => Array.from({length:n}, (_, j) => (i >> j*3)&7));
const signs = all.map(path => Math.sign(path.reduce((acc,i) => acc+context[i].o,0)));
for (const [i,path] of all.entries()) {
  const sig = keys(path);
  for (const [j,key] of sig.entries()) {
    if (!maps[j].has(key)) maps[j].set(key,new Set());
    maps[j].get(key).add(signs[i]);
  }
}
let prefixChecks=0;
const res = maps.map(m => ({classes:m.size, certified:0, positiveAndNegative:0}));
for (const [i,path] of all.entries()) {
  const sig = keys(path);
  const sets = sig.map((key,j) => maps[j].get(key));
  sets.forEach((g,j) => {
    assert(g.has(signs[i]));
    if (g.size===1) res[j].certified++;
    if (g.has(-1)&&g.has(1)) res[j].positiveAndNegative++;
    if (j>0) for (const v of g) assert(sets[j-1].has(v));
  });
  const changed=path.map((v,j)=>j<2?v:(v+1)%8);
  assert.deepEqual(keys(path.slice(0,2)),keys(changed.slice(0,2)));
  prefixChecks++;
}
assert.equal(keys([1])[3],keys([2])[3]);
assert.notEqual(context[1].o,context[2].o);
assert.equal(res[4].certified,all.length);
console.log(JSON.stringify({n:all.length,prefixChecks,results:Object.fromEntries(['initiator','netOI','unorderedOI','orderedOI','openFlag'].map((k,i)=>[k,res[i]]))},null,2));
