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
function overlapped(a,b,k){
  // If both runs cover the overlap, A's last sign is B's first sign
  // on a valid common path, but keep the equality as an explicit guard.
  const bridges=a.tail>=k && b.head>=k && a.last===b.first;
  return {n:a.n+b.n-k,first:a.first,last:b.last,
    head:a.head+(a.head===a.n&&bridges?b.head-k:0),
    tail:b.tail+(b.tail===b.n&&bridges?a.tail-k:0),
    best:Math.max(a.best,b.best,bridges?a.tail+b.head-k:0)};
}
let cases=0,mismatch=0,naiveMaxMismatch=0,naiveOver=0,naiveUnder=0;
for(let t=0;t<3**8;t++){
  let q=t;const s=[];
  for(let i=0;i<8;i++){s.push(A[q%3]);q=Math.floor(q/3);}
  const full=scan(s);
  for(let i=2;i<=7;i++)for(let j=1;j<i;j++){
    const a=scan(s.slice(0,i)),b=scan(s.slice(j)),o=overlapped(a,b,i-j),naive=join(a,b);
    cases++;
    if(keys.some(k=>full[k]!==o[k])) mismatch++;
    if(naive.best!==full.best) naiveMaxMismatch++;
    if(naive.best>full.best) naiveOver++;
    if(naive.best<full.best) naiveUnder++;
  }
}
console.log(JSON.stringify({cases,mismatch,naiveMaxMismatch,naiveOver,naiveUnder}));
if(mismatch||cases!==137781) process.exitCode=1;
