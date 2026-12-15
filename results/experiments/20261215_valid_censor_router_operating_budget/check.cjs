const assert = require("node:assert/strict");
const d=JSON.parse(require("node:fs").readFileSync(process.argv[2],"utf-8"));
let out={};
for(const [year,v] of Object.entries(d.years)){
  const c=Object.values(v.cells), sum=(fn)=>c.reduce((x,k)=>x+fn(k),0);
  assert.ok(c.every(x=>x.repairs+x.harm===x.n));
  const A=sum(x=>x.oracle_gain), B=sum(x=>x.oracle_gain-x.flip_gain), gap=60-v.base;
  assert.ok(Math.abs((v.oracle-v.base)-A)<1e-8);
  assert.ok(B>A && gap>0);
  const tMin=[0,.05,.1,.2,.3,.5].map(f=>[f,(gap+B*f)/A]);
  const fMax=[.5,.75,1].map(t=>[t,(A*t-gap)/B]);
  for(const [f,t] of tMin) assert.ok(Math.abs(v.base+A*t-B*f-60)<1e-8);
  for(const [t,f] of fMax) assert.ok(Math.abs(v.base+A*t-B*f-60)<1e-8);
  out[year]={A,B,gap,random_max_ba:v.base,always_switch_ba:v.base+A-B,tMin,fMax,minimum_informedness:gap/A};
}
console.log(JSON.stringify(out,null,2));
