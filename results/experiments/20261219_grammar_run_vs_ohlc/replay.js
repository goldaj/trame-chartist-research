"use strict";
const A=[-1,0,1], keys=["n","first","last","head","tail","best"];
function scan(s){
  const n=s.length,first=s[0],last=s[n-1];
  let head=0,tail=0,best=0,run=0,prev=0;
  if(first) while(head<n&&s[head]===first) head++;
  if(last) while(tail<n&&s[n-1-tail]===last) tail++;
  for(const x of s){run=x?(x===prev?run+1:1):0;prev=x;best=Math.max(best,run);}
  return {n,first,last,head,tail,best};
}
function join(a,b){
  const connects=a.last!==0&&a.last===b.first;
  return {n:a.n+b.n,first:a.first,last:b.last,
    head:a.head+(connects&&a.head===a.n?b.head:0),
    tail:b.tail+(connects&&b.tail===b.n?a.tail:0),
    best:Math.max(a.best,b.best,connects?a.tail+b.head:0)};
}
const gr=[new Map(),new Map(),new Map()];let example=null;
for(let t=0;t<3**8;t++){
 let q=t;const s=[];let cum=0,min=0,max=0,counts=[0,0,0];
 for(let i=0;i<8;i++){const a=q%3,x=A[a];q=Math.floor(q/3);s.push(x);counts[a]++;cum+=x;min=Math.min(min,cum);max=Math.max(max,cum);}
 const run=scan(s).best,basic=[cum,min,max].join(","),extra=[basic,...counts].join(",");
 [basic,extra,[extra,run].join(",")].forEach((key,i)=>{
   if(!gr[i].has(key))gr[i].set(key,{n:0,run:new Map()});
   const g=gr[i].get(key);g.n++;if(!g.run.has(run))g.run.set(run,s);
   if(i===1&&g.run.size>1&&example===null)example={key,cases:[...g.run.entries()]};
 });
}
const stats=gr.map(g=>{const a=[...g.values()].filter(x=>x.run.size>1);return {groups:g.size,ambiguous:a.length,paths:a.reduce((s,x)=>s+x.n,0)};});
if(!stats[0].ambiguous||!stats[1].ambiguous||stats[2].ambiguous)process.exitCode=1;
console.log(JSON.stringify({stats,example}));
