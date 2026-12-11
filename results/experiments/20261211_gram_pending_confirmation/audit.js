'use strict';
function audit(){
const E=[-1,0,1];
function parse(port,confirm,max=3){
let pending=null,prev=0;
const out=[];
for(let i=0;i<port.length;i++){
 const p=port[i],c=confirm[i];
 if(!p||pending&& (p!==pending.s||i-pending.t>max))pending=null;
 if(p&&p!==prev)pending={s:p,t:i};
 if(pending&&i>pending.t&&c===pending.s){
   out.push([i,i-pending.t,p]);pending=null;
 }
 prev=p;
}
return out;
}
let samples=0,checked=0,expect=0,lag=0,changed=0,caseWitness=0;
const key=(p,c)=>JSON.stringify([p[0],p.at(-1),c[0],c.at(-1),E.map(s=>p.filter(v=>v===s).length),E.map(s=>c.filter(v=>v===s).length)]);
const stats=new Map();
for(let j=0;j<3**10;j++){
 const p=Array.from({length:5},(_,i)=>E[Math.floor(j/3**i)%3]),c=Array.from({length:5},(_,i)=>E[Math.floor(j/3**(i+5))%3]);
 const a=parse(p,c),b=parse(p,[0,...c.slice(0,-1)]);
 for(let n=0;n<=p.length;n++){
   if(JSON.stringify(parse(p.slice(0,n),c.slice(0,n)))!==JSON.stringify(a.filter(x=>x[0]<n)))throw Error("prefix");
   checked++;
 }
 const k=key(p,c),v=stats.get(k)??new Set();
 v.add(a.length);stats.set(k,v);
 samples++;expect+=a.length;lag+=b.length;changed+=JSON.stringify(a)!==JSON.stringify(b);caseWitness+=a.length>0;
}
return {samples,checked,cuts:expect,late_cuts:lag,changed,caseWitness,equalSummaryGroups:stats.size,groupsWithDifferentCutCounts:[...stats.values()].filter(v=>v.size>1).length};
}
console.log(JSON.stringify(audit(), null, 2));
