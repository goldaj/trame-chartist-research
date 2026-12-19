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
let multi=0,disconnected=0,pathsDisconnected=0,maxGroup=0,maxParts=0,componentsRhythmFixed=0,groupsWithFixedPocket=0,mismatches=0;
for(const group of groups.values()){
 const m=group.length;maxGroup=Math.max(maxGroup,m);if(m>1)multi++;
 const idx=new Map(group.map((x,i)=>[x.join(","),i])),adj=group.map(()=>[]);
 const parent=group.map((_,i)=>i);
 function root(i){while(parent[i]!==i)i=parent[i];return i;}
 for(let i=0;i<m;i++)for(let k=0;k<5;k++){
   const j=idx.get(swap(group[i],k).join(","));
   if(j===undefined||j===i)continue;
   adj[i].push(j);
   if(i<j)parent[root(i)]=root(j);
 }
 const seen=new Set(),parts=[];
 for(let i=0;i<m;i++)if(!seen.has(i)){
   const q=[i];seen.add(i);
   for(let p=0;p<q.length;p++)for(const j of adj[q[p]])if(!seen.has(j)){seen.add(j);q.push(j);}
   parts.push(q);
 }
 if(new Set(parent.map((_,i)=>root(i))).size!==parts.length||parts.some(q=>new Set(q.map(root)).size!==1))mismatches++;
 maxParts=Math.max(maxParts,parts.length);
 if(parts.length>1){disconnected++;pathsDisconnected+=m;}
 const rhythms=new Set(group.map(x=>summarise(x).best));
 if(rhythms.size>1){
   const pockets=parts.filter(q=>new Set(q.map(i=>summarise(group[i]).best)).size===1).length;
   if(pockets)groupsWithFixedPocket++;
   componentsRhythmFixed+=pockets;
 }
}
console.log(JSON.stringify({groups:groups.size,multi,disconnected,pathsDisconnected,maxGroup,maxParts,componentsRhythmFixed,groupsWithFixedPocket,mismatches}));
if(mismatches)process.exitCode=1;
