function first(w){
 let hi=w[0],lo=w[0],down=false;
 for(let j=1;j<w.length;j++){
  const x=w[j];
  if(!down){hi=Math.max(hi,x);if(hi-x>=2){lo=x;down=true;}}
  else {lo=Math.min(lo,x);if(x-lo>=2)return j;}
 }
 return -1;
}
function extend(cur,x,j,L,H){
 let [,mask,down,bound,cut]=cur;
 if(x===L)mask|=1;
 if(x===H)mask|=2;
 if(cut===-1){
  if(!down){
   bound=Math.max(bound,x);
   if(bound-x>=2){down=1;bound=x;}
  }else{
   bound=Math.min(bound,x);
   if(x-bound>=2){cut=j;bound=0;down=0;}
  }
 }
 return [x,mask,down,bound,cut];
}
function dp(n,L,H,o,c,read){
 let seen=0;const start=[o,(o===L?1:0)|(o===H?2:0),0,o,-1];
 let S=new Map([[start.join(","),start]]);
 for(let j=1;j<=n;j++){
  const T=new Map(),fixed=j===n?c:read.get(j);
  for(const z of S.values()){
   const lo=Math.max(L,z[0]-2),hi=Math.min(H,z[0]+2);
   for(let x=lo;x<=hi;x++){
    if(fixed!==undefined&&x!==fixed)continue;
    const q=extend(z,x,j,L,H);
    T.set(q.join(","),q);
   }
  }
  seen+=T.size; S=T;
 }
 const I=[...new Set([...S.values()].filter(z=>z[1]===3).map(z=>z[4]))].sort((a,b)=>a-b);
 return {I,seen};
}
const n=6;const F=new Map();const q=5**n;
for(let i=0;i<q;i++){
 const w=[0];for(let j=0;j<n;j++)w.push(w.at(-1)+Math.floor(i/5**j)%5-2);
 const f=first(w);const L=Math.min(...w),H=Math.max(...w),c=w.at(-1);
 for(let a=1;a<n;a++)for(let b=a+1;b<n;b++){
  const key=[L,H,c,a,w[a],b,w[b]].join(",");
  if(!F.has(key))F.set(key,new Set());
  F.get(key).add(f);
 }
}
let count=0,maxSeen=0;
for(const [k,S] of F){
 const [L,H,c,a,va,b,vb]=k.split(",").map(Number);
 const {I,seen}=dp(n,L,H,0,c,new Map([[a,va],[b,vb]]));
 if(I.join(",")!==[...S].sort((u,v)=>u-v).join(","))throw Error("DP differs from enumeration");
 maxSeen=Math.max(maxSeen,seen);
 count++;
}
const free=dp(60,-6,6,0,0,new Map());
const sampled=dp(60,-6,6,0,0,new Map([[20,0],[40,0]]));
if(sampled.I.some(x=>!free.I.includes(x)))throw Error("sample increased uncertainty");
console.log(JSON.stringify({paths:q,observation_groups:count,max_states_small:maxSeen,free,sampled},null,2));
