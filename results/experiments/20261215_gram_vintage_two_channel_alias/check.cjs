const assert = require("node:assert/strict");
const E=[-1,0,1],p=E.flatMap(a=>E.map(b=>[a,b]));
const z={};
function run(n){
 const classes=new Map();let total=0,emit=0,zrule=0,falseAlarm=0,earlyWrong=0;
 function dfs(w){
  if(w.length<n){for(const x of p)dfs([...w,x]);return;}
  total++;
  const u=w.map(([a,b])=>a+b),i=w.findIndex(([a,b])=>a*b<0),k=u.indexOf(0);
  const c=i<0?'none':(i+1)+":"+(w[i][0]>0?'+':'-');
  classes.set(u.join(','),(classes.get(u.join(','))||new Set()).add(c));
  emit+=i>=0; zrule+=k>=0; falseAlarm+=k>=0&&i<0;
  earlyWrong+=k>=0&&i>=0&&k!==i;
 }
 dfs([]);
 const metrics={typed:total,emits:emit,compressed:classes.size,ambiguous:0,definitely_none:0,
  definitely_emits:0,zero_rule_arms:zrule,zero_rule_false_alarm:falseAlarm,zero_rule_wrong_front_when_event:earlyWrong};
 for(const [w,c] of classes){
   const u=w.split(',').map(Number),zeros=u.filter(v=>v===0).length;
   assert.equal(c.size,1+2*zeros);
   assert.ok(c.has('none'));
   for(let i=0;i<n;i++)if(u[i]===0){assert.ok(c.has((i+1)+':+'));assert.ok(c.has((i+1)+':-'));}
   metrics.ambiguous+=c.size>1;
   metrics.definitely_none+=c.size===1;
   metrics.definitely_emits+=!c.has('none');
 }
 return metrics;
}
for(let n=1;n<=3;n++)z[n]=run(n);
console.log(JSON.stringify(z,null,2));
