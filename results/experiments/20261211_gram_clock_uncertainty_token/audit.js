'use strict';
function audit(){
const E=[-1,0,1];
function events(p,q){
let tape=0,labels=[];
for(let i=2;i<p.length;i++){
 const w=[0,1,2].map(j=>p[i]===q[i-j]&&p[i]!==0?p[i]:0);
 const m=(w.includes(-1)?1:0)|(w.includes(1)?2:0)|(w.includes(0)?4:0);
 if(m!==tape){labels.push([i,m]);tape=m;}
}
return labels;
}
let checked=0,different=0,groups=new Map(),types={};
for(let j=0;j<3**10;j++){
 const p=Array.from({length:5},(_,i)=>E[Math.floor(j/3**i)%3]),q=Array.from({length:5},(_,i)=>E[Math.floor(j/3**(i+5))%3]);
 const w=events(p,q);
 for(const [i,t] of w)types[t]=(types[t]??0)+1;
 for(let i=0;i<=p.length;i++){
  if(JSON.stringify(events(p.slice(0,i),q.slice(0,i)))!==JSON.stringify(w.filter(x=>x[0]<i)))throw Error("prefix");
  checked++;
 }
 const exact=q.map((v,i)=>i>=2&&v===p[i]&&v!==0?v:0).slice(2);
 const k=JSON.stringify(exact),s=groups.get(k)??new Set();
 s.add(JSON.stringify(w));groups.set(k,s);
 // A token's unanimous direction can only be the exact arm's action.
 for(const [i,t] of w){
  if(t===1&&exact[i-2]!==-1||t===2&&exact[i-2]!==1)throw Error("impossible");
 }
}
return {checked,types,exact_histories:groups.size, exact_histories_with_several_ambiguity_parses:[...groups.values()].filter(g=>g.size>1).length};
}
console.log(JSON.stringify(audit(), null, 2));
