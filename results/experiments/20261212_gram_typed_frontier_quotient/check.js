const T=[
 [[0,0,3,3],[0,0,3,3],[1,1,2,1],[2,2,4,2],[2,2,4,2]],
 [[0,0,4,1],[0,0,2,3],[1,2,4,1],[1,1,4,2],[3,4,5,3]],
 [[0,0,5,1],[0,1,5,1],[1,1,5,1],[2,3,5,1],[3,3,5,1],[3,3,5,2]]
];
const best=(m,k,n)=>m.set(k,Math.max(m.get(k)??-1,n));
const key=b=>b.map(x=>x.join(",")).sort().join(";");
const unkey=k=>k?k.split(";").map(s=>s.split(",").map(Number)):[];
const active=(r,t)=>r[1]>=t;
const canon=(b,t)=>b.filter(r=>r[1]>t).map(([a,d,c])=>[Math.max(a,t+1),d,c]);
function stepIDs(T,m,t,b){
 const newMask=T.reduce((s,r,k)=>r[0]===t?s|(1<<k):s,0);
 const keep=T.reduce((s,r,k)=>r[2]>t?s|(1<<k):s,0);
 const M=new Map();
 for(let [state,p] of m){
   const u=state|newMask;
   best(M,u&keep,p);
   T.forEach(([_,a,d,c],k)=>{
     if(u&(1<<k)&&a<=t&&t<=d&&(c&b))best(M,(u&~(1<<k))&keep,p+1);
   });
 }
 return M;
}
function quotient(T,m,t){
 const M=new Map();
 for(let [u,p] of m)
   best(M,key(canon(T.flatMap(([_,a,d,c],k)=>u&(1<<k)?[[a,d,c]]:[]),t)),p);
 return M;
}
function stepQ(T,m,t,b){
 const arrival=T.flatMap(([s,a,d,c])=>s===t?[[a,d,c]]:[]);
 const M=new Map();
 for(let [k,p] of m){
  const u=unkey(k).concat(arrival).filter(r=>active(r,t));
  best(M,key(canon(u,t)),p);
  u.forEach(([a,d,c],i)=>{if(a<=t&&(c&b))best(M,key(canon(u.filter((_,k)=>k!==i),t)),p+1);});
 }
 return M;
}
let prefixes=0,sumID=0,sumQ=0,maxID=0,maxQ=0,strict=0;
for(const tt of T)for(let w=0;w<3**6;w++){
 let A=new Map([[0,0]]), Q=new Map([["",0]]);
 for(let t=0;t<6;t++){
  const b=Math.floor(w/3**t)%3;
  A=stepIDs(tt,A,t,b);Q=stepQ(tt,Q,t,b);
  const K=quotient(tt,A,t);
  if(K.size!==Q.size||[...K].some(([k,p])=>Q.get(k)!==p))throw Error("quotient mismatch");
  if(Math.max(...A.values())!==Math.max(...Q.values()))throw Error("max mismatch");
  prefixes++;sumID+=A.size;sumQ+=Q.size;strict+=+(A.size>Q.size);
  maxID=Math.max(maxID,A.size);maxQ=Math.max(maxQ,Q.size);
 }
}
console.log(JSON.stringify({prefixes,sumID,sumQ,maxID,maxQ,strict}));
