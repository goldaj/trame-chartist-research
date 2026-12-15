const assert = require("node:assert/strict");
const E=[-1,0,1];
function frontier(a){
  for(let i=2;i<a.length;i++) if(a[i-2]>a[i-1]&&a[i-1]>a[i]) return i+1;
  return 0;
}
function brute(a){
  const ans=new Set();
  function dfs(v){
    if(v.length===a.length){ans.add(frontier(v));return;}
    for(const e of E)dfs([...v,a[v.length]+e]);
  }
  dfs([]);return ans;
}
function single(a){
  const s=new Set([frontier(a)]);
  for(let i=0;i<a.length;i++)for(const d of [-1,1]){
    const p=a.slice();p[i]+=d;s.add(frontier(p));
  }
  return s;
}
function precise(a){
  let states=E.map(e=>[a[0]+e,0,0]);
  for(let i=1;i<a.length;i++){
    const next=new Map();
    for(const [prev,fall,f] of states) for(const e of E){
      const x=a[i]+e,d=Number(x<prev),hit=f||((fall&&d)?i+1:0);
      const n=hit?[0,0,hit]:[x,d,0];next.set(n.join(","),n);
    }
    states=[...next.values()];
  }
  return new Set(states.map(x=>x[2]));
}
const eq=(a,b)=>a.size===b.size&&[...a].every(x=>b.has(x));
const r={full:3125, prefixes:0,nominal_emits:0,single_certain_emit:0,all_certain_emit:0,all_forced_somewhere_but_ambiguous:0,all_impossible:0,single_missed_possible:0,counterexample:null};
for(let k=0;k<r.full;k++){
  const a=Array.from({length:5},(_,i)=>Math.floor(k/5**i)%5-2);
  let fixed=0;
  for(let i=1;i<=5;i++){
    const p=a.slice(0,i), t=precise(p), b=brute(p);
    assert.ok(eq(t,b));r.prefixes++;
    if(fixed)assert.ok(eq(t,new Set([fixed])));
    if(t.size===1&&!t.has(0)) fixed=[...t][0];
  }
  const b=precise(a), s=single(a), n=frontier(a);
  r.nominal_emits+=Number(n>0);
  r.single_certain_emit+=Number(s.size===1&&!s.has(0));
  r.all_certain_emit+=Number(b.size===1&&!b.has(0));
  r.all_forced_somewhere_but_ambiguous+=Number(!b.has(0)&&b.size>1);
  r.all_impossible+=Number(b.size===1&&b.has(0));
  r.single_missed_possible+=Number(s.size===1&&s.has(0)&&b.size>1);
  if(!r.counterexample&&s.size===1&&!s.has(0)&&b.size>1)r.counterexample={a, single:[...s], joint:[...b].sort((a,b)=>a-b)};
}
assert.ok(eq(precise([3,0,-3]),new Set([3])));
assert.ok(eq(precise([3,0,-3,2,2]),new Set([3])));
assert.ok(r.all_certain_emit===0 && r.all_forced_somewhere_but_ambiguous===0);
console.log(JSON.stringify(r,null,2));
