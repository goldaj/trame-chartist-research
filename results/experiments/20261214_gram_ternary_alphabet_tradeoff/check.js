const qs=[1,2,3,4,8,16,32];
const alphabet=(q,sc)=>Array.from({length:2*q},(_,i)=>(i<q?i-q:i-q+1)*sc);
function exact(q,sc){
 const a=alphabet(q,sc),G=new Map();
 for(const x of a)for(const y of a){
  if(x+y===0)continue;
  const g=G.get(x+y)??{n:0,raw:new Map(),sorted:new Map()};
  g.n++;g.raw.set(y,(g.raw.get(y)??0)+1);
  const z=Math.max(x,y);g.sorted.set(z,(g.sorted.get(z)??0)+1);G.set(x+y,g);
 }
 function count(n,m){
  let a=0,b=0;for(const w of m.values()){a+=w*w;b+=w*w*w;}
  return n*n*n-3*n*a+2*b;
 }
 let emitted=0,oriented=0,sorted=0;
 for(const {n,raw,sorted:m} of G.values()){emitted+=n**3;oriented+=count(n,raw);sorted+=count(n,m);}
 return {possible:(2*q)**6,emitted,oriented,sorted};
}
function brute(q){
 const a=alphabet(q,1), val={possible:0,emitted:0,oriented:0,sorted:0};
 function round(w){
  if(w.length<6){for(const x of a)round([...w,x]);return;}
  val.possible++;const S=[0,1,2].map(j=>w[j]+w[j+3]);
  if(!S[0]||!S.every(s=>s===S[0]))return;
  val.emitted++;val.oriented+=+(new Set(w.slice(3)).size===3);
  val.sorted+=+(new Set([0,1,2].map(j=>Math.max(w[j],w[j+3]))).size===3);
 }
 round([]);return val;
}
const results=Object.fromEntries(qs.map(q=>{
 const v=exact(q,1),w=exact(q,2);
 if(JSON.stringify(v)!==JSON.stringify(w))throw Error('scale');
 if(q<=3&&JSON.stringify(v)!==JSON.stringify(brute(q)))throw Error('formula');
 return [q,{...v,emitRate:v.emitted/v.possible,nonnullIfEmit:v.oriented/v.emitted,nonnullRate:v.oriented/v.possible,sortedRate:v.sorted/v.possible}];
}));
console.log(JSON.stringify(results,null,2));