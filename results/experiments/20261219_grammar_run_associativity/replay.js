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
let cases=0,mismatch=0,isolated=0,reversalMaxMismatch=0,reversalEdgesDifferent=0;
const same=(a,b)=>keys.every(k=>a[k]===b[k]);
for(let t=0;t<3**8;t++){
  let q=t;const s=[];
  for(let i=0;i<8;i++){s.push(A[q%3]);q=Math.floor(q/3);}
  const full=scan(s),rev=scan(s.slice().reverse());
  if(full.best!==rev.best) reversalMaxMismatch++;
  if(keys.slice(1,5).some(k=>full[k]!==rev[k])) reversalEdgesDifferent++;
  for(let i=1;i<7;i++)for(let j=i+1;j<8;j++){
    const a=scan(s.slice(0,i)),b=scan(s.slice(i,j)),c=scan(s.slice(j));
    cases++;
    if(!same(full,join(join(a,b),c))||!same(full,join(a,join(b,c)))) mismatch++;
    if(Math.max(a.best,b.best,c.best)<full.best) isolated++;
  }
}
console.log(JSON.stringify({cases,mismatch,isolated,reversalMaxMismatch,reversalEdgesDifferent}));
if(mismatch||reversalMaxMismatch||cases!==137781) process.exitCode=1;
