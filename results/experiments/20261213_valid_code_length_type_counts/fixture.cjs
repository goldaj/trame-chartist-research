// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const factorial=n=>n<2?1n:BigInt(n)*factorial(n-1);
const prob=(u,v)=>[factorial(u)*factorial(v),factorial(u+v+1)];
const eq=([a,b],[c,d])=>assert.equal(a*d,c*b);
const sign=(a,b,c,d)=>c*b>=4n*a*d?1:a*d>=4n*c*b?-1:0;
const G=new Map();let total=0,mismatches=0;
for(let i=0;i<4096;i++){
 const w=Array.from({length:12},(_,k)=>(i>>(11-k))&1);
 const I=[1,1],M=[[1,1],[1,1]];let a=1n,b=2n,c=1n,d=2n,stop=null,countStop=null;
 for(let j=1;j<12;j++){
  const u=w[j-1],v=w[j];a*=BigInt(I[v]);b*=BigInt(I[0]+I[1]);I[v]++;
  c*=BigInt(M[u][v]);d*=BigInt(M[u][0]+M[u][1]);M[u][v]++;
  const [g,h]=prob(...I.map(x=>x-1)),[k,l]=prob(...M[0].map(x=>x-1)),[m,n]=prob(...M[1].map(x=>x-1));
  eq([a,b],[g,2n*h]);eq([c,d],[k*m,2n*l*n]);
  const s=sign(a,b,c,d),t=sign(g,h,k*m,l*n);
  assert.equal(s,t);
  if(j>=3&&s&&!stop)stop=[j+1,s];
  if(j>=3&&t&&!countStop)countStop=[j+1,t];
  total++;
 }
 mismatches+=+(JSON.stringify(stop)!==JSON.stringify(countStop));
 const key=JSON.stringify([w[0],M.map(x=>x.map(y=>y-1))]);
 const g=G.get(key)??{calls:new Map(),n:0};g.n++;
 if(!g.calls.has(JSON.stringify(stop)))g.calls.set(JSON.stringify(stop),w.join(""));
 G.set(key,g);
}
assert.equal(mismatches,0);
const ambiguous=[...G].filter(([k,g])=>g.calls.size>1);
const e=ambiguous.find(([k,g])=>g.calls.has("null"));
console.log(JSON.stringify({scanned:4096,prefix_checks:total,boundary_mismatches:mismatches,terminal_classes:G.size,ambiguous_terminal_classes:ambiguous.length,words_in_ambiguous:ambiguous.reduce((s,[k,g])=>s+g.n,0),example:e&&{terminal:JSON.parse(e[0]),calls:[...e[1].calls]}},null,2));