const assert = require("node:assert/strict");
function c(a,b){
  if(b<0||b>a)return 0;
  let p=1;for(let i=1;i<=b;i++)p*= (a-b+i)/i;
  return p;
}
function nullDist(n,k,draw){
  return Array.from({length:draw+1},(_,x)=>c(k,x)*c(n-k,draw-x)/c(n,draw));
}
function evalNull(n,k){
  const one=nullDist(n,k,40), both=Array(81).fill(0);
  for(let i=0;i<41;i++)for(let j=0;j<41;j++)both[i+j]+=one[i]*one[j];
  assert.ok(Math.abs(both.reduce((a,b)=>a+b,0)-1)<1e-12);
  return {expected_repairs:both.reduce((v,p,i)=>v+p*i,0),ge56:both.slice(56).reduce((a,b)=>a+b,0),ge70:both.slice(70).reduce((a,b)=>a+b,0)};
}
const out={pooled:evalNull(200,100),within_regime:evalNull(100,70),fixture:{n:600,flips:80,base_ba:50,regime_only_ba:50+100*(56-24)/600,positive_control_ba:50+100*(70-10)/600}};
assert.ok(out.pooled.ge56<0.001 && out.within_regime.ge56>0.4 && out.within_regime.ge70<0.001);
console.log(JSON.stringify(out,null,2));
