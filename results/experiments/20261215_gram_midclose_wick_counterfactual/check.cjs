const assert = require("node:assert/strict");
const grid = 5, siteNames = ["H0","L0","H1","L1","H2","L2"];
const lost = Array(6).fill(0), gained = Array(6).fill(0), candidate = Array(6).fill(0);
const reverseLost = Array(6).fill(0), reverseGained = Array(6).fill(0);
let n = 0, emit = 0, fragile = 0, interiorEmit=0, interiorFragile=0;
function certificate(mid, sign){
  return sign*(mid[1]-mid[0])<0 && sign*(mid[2]-mid[1])<0;
}
for(let a=1;a<=3;a++) for(let b=1;b<=3;b++) for(let k=0;k<grid**6;k++){
  const w = siteNames.map((_,j)=>Math.floor(k/grid**j)%grid);
  const mid = [1+w[0]-w[1], 2+a+w[2]-w[3], 2+2*a+b+w[4]-w[5]];
  const e=certificate(mid,1), interior=w.every(v=>v<4);
  assert.equal(e,certificate(mid.map(x=>-x),-1));
  assert.equal(e,certificate(mid.map(x=>x+100),1));
  n++; emit+=e; interiorEmit+=e&&interior;
  let changed=false;
  for(let j=0;j<6;j++){
    if(w[j]>0){
      const p=mid.slice();
      p[Math.floor(j/2)]-=j%2===0?1:-1;
      const f=certificate(p,1);
      if(e&&!f) reverseLost[j]++;
      if(!e&&f) reverseGained[j]++;
    }
    if(w[j]===4) continue;
    const pert = mid.slice();
    pert[Math.floor(j/2)]+=j%2===0?1:-1;
    const f=certificate(pert,1);
    if(e) candidate[j]++;
    if(e&&!f){lost[j]++;changed=true;}
    if(!e&&f) gained[j]++;
  }
  fragile+=changed; interiorFragile+=changed&&interior;
}
for(let j=0;j<6;j++){assert.equal(gained[j],reverseLost[j]);assert.equal(lost[j],reverseGained[j]);}
assert.equal(n,140625);
assert.ok(emit>0 && fragile>0 && fragile<=emit);
assert.ok(lost[0]===0 && lost[5]===0);
assert.ok(gained[1]===0 && gained[4]===0);
console.log(JSON.stringify({n,emit,fragile,interiorEmit,interiorFragile, rows:siteNames.map((site,j)=>({site,candidate:candidate[j],lost:lost[j],gained:gained[j]})), bodyControlFlips:0},null,2));
