/* node research/trame_parallel/gram_reversal_access_gap.js : fixtures only */
const W=7;
function neighbors(s,anchored){
 const rr=[];for(let i=0;i<s.length-1;i++){
  if(anchored&&i>0)break;
  for(let j=i+2;j<=s.length;j++)rr.push(s.slice(0,i)+[...s.slice(i,j)].reverse().join("")+s.slice(j));
 }
 return rr;
}
function distances(n,anchored){
 const target=Array.from({length:n},(_,i)=>i).join(""),queue=[target],d=new Map([[target,0]]);
 for(let i=0;i<queue.length;i++)for(const p of neighbors(queue[i],anchored))if(!d.has(p)){d.set(p,d.get(queue[i])+1);queue.push(p)}
 if(d.size!==target.split("").reduce((a,_,i)=>a*(i+1),1))throw Error("coverage");
 for(const [p,k] of d)if(p!==target&&k!==1+Math.min(...neighbors(p,anchored).map(q=>d.get(q))))throw Error("optimality");
 return d;
}
function rank(s){return Array.from(s,(_,i)=>Array.from(s,(x,j)=>+(x<s[i]||(x===s[i]&&j<i))).reduce((a,b)=>a+b)).join("")}
function audit(){
 const P=[],G=[];let opt=0;
 for(let n=2;n<=W;n++){
  P[n]=distances(n,true);G[n]=distances(n,false);
  for(const [k,v] of P[n]){if(v<G[n].get(k))throw Error("dominance");opt++}
 }
 function first(s){let seen=false;
 for(let n=2;n<=s.length;n++){
  const p=rank(s.slice(0,n)),l=P[n].get(p),g=G[n].get(p);
  if(seen&&g>=2&&l>g)return [n,l,g];
  if(l===g&&g>0)seen=true;
 }return [0,0,0]}
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<4**W;id++){
  const s=Array.from({length:W},(_,i)=>(id>>2*i)&3).join(""),q=first(s);
  counts[q[0]]++;rev+=+(q[0]!==first([...s].reverse().join(""))[0]);
  const key=[...s].sort().join("")+":"+Array.from(s,(x,i)=>[...s.slice(i+1)].filter(y=>y<x).length).reduce((a,b)=>a+b);
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q[0]>0)]??={s,q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,opt,words:4**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
