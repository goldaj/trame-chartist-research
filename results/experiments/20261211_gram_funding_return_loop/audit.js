'use strict';
function audit(){
const paths=[[]];for(let n=0;n<6;n++)paths.push(...paths.filter(x=>x.length===n).flatMap(x=>[-1,0,1].map(s=>[...x,s])));
function parse(p,expiry){let anchors=[],out=[];for(let i=0;i<p.length;i++){if(expiry.includes(i))anchors=[];if(anchors.at(-1)!==p[i])anchors.push(p[i]);if(anchors.length>=3&&anchors.at(-1)===anchors.at(-3)){out.push(i);anchors=[p[i]]}}return out}
const equalGroups=new Map();let changedByExpiry=0,continuity=0,cases=0;
for(const p of paths.filter(x=>x.length===6)){
 const a=parse(p,[]),b=parse(p,[3]),c=parse(p,[3,5]);
 const key=JSON.stringify([p[0],p.at(-1),[-1,0,1].map(s=>p.filter(x=>x===s).length),p.slice(1).filter((x,i)=>x!==p[i]).length]);
 if(!equalGroups.has(key))equalGroups.set(key,new Set());equalGroups.get(key).add(JSON.stringify(a));
 changedByExpiry+=JSON.stringify(a)!==JSON.stringify(b);continuity+=JSON.stringify(b)!==JSON.stringify(c);
 for(let i=0;i<=p.length;i++){if(JSON.stringify(parse(p.slice(0,i),[3]))!==JSON.stringify(b.filter(x=>x<i)))throw Error("Noncausal");cases++}
}
return {paths:729, groups:equalGroups.size, groupCutsDifferent:[...equalGroups.values()].filter(s=>s.size>1).length, expiryResetChanges:changedByExpiry, anotherExpiryChanges:continuity, prefixChecks:cases, sample:{drift:[-1,-1,0,0,1,1],loop:[-1,0,-1,0,1,1]}}
}
console.log(JSON.stringify(audit(), null, 2));
