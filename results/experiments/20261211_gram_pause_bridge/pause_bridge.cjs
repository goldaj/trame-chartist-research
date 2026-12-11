// node pause_bridge.cjs; synthetic finite audit.
const assert=require("node:assert/strict");
const S=Math.sign;
function cut(bridge,events,marketClosedBefore,t){
 const [x0,x1]=bridge;
 if(x1.time>=t)return [];
 if(!marketClosedBefore||!x0)return ["unknown"];
 const g=S(x1.p-x0.p),out=[g];
 for(const x of events){
  if(x.time>=t)break;
  const z=S(x.p-x1.p);
  if(g*z<0){out.push("contradiction");return out}
 }
 return out;
}
const results={cases:0,contradictions:0,hiddenByTotal:0};
const before={time:1,p:100};
const groups={total:new Map(),reset:new Map()};
for(let g=-4;g<=4;g++)for(let d=-4;d<=4;d++){
 const open={time:3,p:100+g};const e={time:5,p:100+g+d};
 const a=cut([before,open],[e],true,7), rev=cut([before,{...open,p:100-g}],[{...e,p:100-g-d}],true,7);
 const change=a.length===2;
 assert.deepEqual(cut([before,open],[e],true,3),[]);
 assert.deepEqual(cut([before,open],[e],true,5),[S(g)]);
 assert.deepEqual(cut([before,open],[e],false,7),["unknown"]);
 assert.deepEqual(cut([null,open],[e],true,7),["unknown"]);
 assert.equal(change,rev.length===2);
 assert.equal(a[0]+rev[0],0);
 results.cases++;
 if(change){results.contradictions++;if(S(g+d)===S(g))results.hiddenByTotal++}
 for(const [w,k] of [["total",g+d],["reset",d]]){
  if(!groups[w].has(k))groups[w].set(k,new Set());
  groups[w].get(k).add(change);
 }
}
for(const k of Object.keys(groups))results[k+"Ambiguities"]=[...groups[k].values()].filter(s=>s.size>1).length;
console.log(JSON.stringify(results,null,2));
