// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a;};
const reduce=(a,b)=>{const g=gcd(a,b);return [a/g,b/g]};
const add=([a,b],[c,d])=>reduce(a*d+b*c,b*d);
function read(w){
 const I=[1,1],M=[[1,1],[1,1]];
 let a=1n,b=2n,c=1n,d=2n,stop=null,final=0;
 for(let i=1;i<w.length;i++){
  const x=w[i],u=w[i-1];
  a*=BigInt(I[x]);b*=BigInt(I[0]+I[1]);I[x]++;
  c*=BigInt(M[u][x]);d*=BigInt(M[u][0]+M[u][1]);M[u][x]++;
  final=c*b>=4n*a*d?1:a*d>=4n*c*b?-1:0;
  if(i>=3&&final&&!stop)stop=[i+1,final];
 }
 return {stop,final,a,b,c,d};
}
let sums=[0,0,0],md=[0n,1n],iid=[0n,1n],lateNeutral=0,lateOpposite=0,prefixChecks=0;
const groups=new Map();
for(let i=0;i<4096;i++){
 const w=Array.from({length:12},(_,k)=>(i>>(11-k))&1);
 const r=read(w);
 sums[(r.stop?.[1]??0)+1]++;
 md=add(md,[r.c,r.d]);iid=add(iid,[r.a,r.b]);
 if(r.stop&&!r.final)lateNeutral++;
 if(r.stop&&r.final===-r.stop[1])lateOpposite++;
 for(let k=4;k<=12;k++){
  const x=w.slice(0,k), rr=read(x);
  assert.deepEqual(rr.stop,r.stop&&r.stop[0]<=k?r.stop:null);prefixChecks++;
  const key=JSON.stringify([k,x.reduce((a,b)=>a+b),x[0],x.at(-1),x.filter((z,j)=>j>0&&z!==x[j-1]).length]);
  const g=groups.get(key)??{calls:new Map(),prefixes:new Set()};
  if(g.prefixes.has(x.join("")))continue;
  g.prefixes.add(x.join(""));
  if(!g.calls.has(JSON.stringify(rr.stop)))g.calls.set(JSON.stringify(rr.stop),x.join(""));
  groups.set(key,g);
 }
}
assert.deepEqual(md,[1n,1n]);assert.deepEqual(iid,[1n,1n]);
const amb=[...groups].filter(([k,g])=>g.calls.size>1);
const ex=amb.reduce((u,v)=>!u||JSON.parse(v[0])[0]<JSON.parse(u[0])[0]?v:u,null);
console.log(JSON.stringify({scanned:4096,closures:{iid:sums[0],absent:sums[1],markov:sums[2]},lateNeutral,lateOpposite,prefixChecks,controlGroups:groups.size,ambiguous:amb.length,example:ex&&{witness:JSON.parse(ex[0]),calls:[...ex[1].calls]}},null,2));