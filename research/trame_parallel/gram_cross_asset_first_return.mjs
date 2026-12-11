import assert from "node:assert/strict";
const step={R:[1,0],U:[0,1],L:[-1,0],D:[0,-1]};
const flip={R:"R",U:"D",L:"L",D:"U"};
export function scan(w){
 let x=0,y=0,a=0;const closed=[];
 for(let i=0;i<w.length;i++){
  const [u,v]=step[w[i]];
  a+=x*v-y*u;x+=u;y+=v;
  if(x===0&&y===0){closed.push([i+1,a]);a=0;}
 }
 return {closed,open_endpoint:[x,y]};
}
const repr=(v)=>JSON.stringify(v);
const modes=new Map();
for(let m=0;m<65536;m++){
 const w=Array.from({length:8},(_,i)=>"RULD"[(m>>(2*i))&3]).join("");
 const out=scan(w),r=scan(Array.from(w,c=>flip[c]).join(""));
 assert.deepEqual(r.closed,out.closed.map(([t,a])=>[t,-a||0]));
 for(let i=0;i<=w.length;i++) assert.deepEqual(scan(w.slice(0,i)).closed,out.closed.filter(([t])=>t<=i));
 const key=repr(["RULD".split("").map(c=>w.split(c).length-1),out.open_endpoint,out.closed.map(([t,a])=>[t,Math.abs(a)])]);
 const bucket=modes.get(key)??new Set();
 bucket.add(repr(out.closed.map(([,a])=>Math.sign(a))));
 modes.set(key,bucket);
}
assert.deepEqual(scan("RULD").closed,[[4,2]]);
assert.deepEqual(scan("URDL").closed,[[4,-2]]);
console.log(JSON.stringify({words:65536,matched_control_classes:modes.size,classes_split_by_orientation:[...modes.values()].filter(s=>s.size>1).length,prefix_reflection_checks:true},null,2));
