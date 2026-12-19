"use strict";
const A=[-2,-1,0,1,2];
function summarise(a){
 let p=0,lo=0,hi=0,prev=0,run=0,best=0;
 for(const x of a){p+=x;lo=Math.min(lo,p);hi=Math.max(hi,p);const v=Math.sign(x);run=v?(v===prev?run+1:1):0;prev=v;best=Math.max(best,run);}
 return {ohlc:[0,hi,lo,p].join(","),best};
}
function swap(a,i){const b=[...a];[b[i],b[i+1]]=[b[i+1],b[i]];return b;}
function key(a){return [...a].sort((a,b)=>a-b).join(",");}
const groups=new Map();
for(let n=0;n<5**6;n++){
 let q=n;const s=[];for(let i=0;i<6;i++){s.push(A[q%5]);q=Math.floor(q/5);}
 const p=summarise(s),k=[p.ohlc,key(s)].join(";");
 if(!groups.has(k))groups.set(k,[]);
 groups.get(k).push(s);
}
function components(group,d){
 const idx=new Map(group.map((x,i)=>[x.join(","),i])),p=group.map((_,i)=>i);
 function root(i){while(i!==p[i])i=p[i];return i;}
 for(let i=0;i<group.length;i++)for(let a=0;a<6;a++)for(let b=a+1;b<6&&b-a<=d;b++){
   const x=[...group[i]];[x[a],x[b]]=[x[b],x[a]];
   const k=idx.get(x.join(","));
   if(k!==undefined&&i<k)p[root(i)]=root(k);
 }
 const parts=new Map();
 group.forEach((s,i)=>{const a=root(i);if(!parts.has(a))parts.set(a,new Set());parts.get(a).add(summarise(s).best);});
 return [...parts.values()];
}
const r=[1,2,5].map(d=>({d,disconnected:0,fixedPocket:0,paths:0}));let violations=0;
for(const group of groups.values()){
 const a=r.map(o=>components(group,o.d));
 if(a[2].length>a[1].length||a[1].length>a[0].length)violations++;
 const varied=new Set(group.map(x=>summarise(x).best)).size>1;
 r.forEach((o,i)=>{if(a[i].length>1){o.disconnected++;o.paths+=group.length;}if(varied&&a[i].some(x=>x.size===1))o.fixedPocket++;});
}
console.log(JSON.stringify({r,violations}));
if(violations||r[0].disconnected!==175||r[0].fixedPocket!==75||r[0].paths!==2742)process.exitCode=1;
