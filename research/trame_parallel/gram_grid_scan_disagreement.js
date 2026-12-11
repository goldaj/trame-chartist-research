/* node research/trame_parallel/gram_grid_scan_disagreement.js : fixtures only */
const W=4,N=16;
function morton(v){const x=v%4,y=v>>2;return (x&1)+2*(y&1)+2*(x&2)+4*(y&2)}
function serpent(v){const x=v%4,y=v>>2;return 4*y+(y%2?3-x:x)}
function audit(){
 for(const f of [morton,serpent])if(new Set(Array.from({length:N},(_,i)=>f(i))).size!==N)throw Error("bijection");
 function front(w,verify=false){
  let a=0,b=0,seen=false,checks=0;
  for(let n=1;n<=w.length;n++){
   const x=morton(w[n-1]),y=serpent(w[n-1]);
   for(let j=0;j<n-1;j++){a+=Math.sign(x-morton(w[j]));b+=Math.sign(y-serpent(w[j]))}
   if(verify){
    const brute=f=>{
     const x=w.slice(0,n).map(f);let inc=0,dec=0;
     for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){inc+=+(x[i]<x[j]);dec+=+(x[i]>x[j]);}
     return inc-dec;
    };
    if(brute(morton)!==a||brute(serpent)!==b)throw Error("score mismatch");
    checks++;
   }
   if(seen&&a*b<0)return {n,a,b,checks};
   if(a*b>0)seen=true;
  }
  return {n:0,a:0,b:0,checks};
 }
 let checks=0,rev=0,witness=null;
 const counts=Array(W+1).fill(0),patterns=new Map();
 for(let id=0;id<N**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>(4*i))&15),q=front(w,true);
  checks+=q.checks;counts[q.n]++;rev+=+(q.n!==front(w.slice().reverse()).n);
  const key=w.slice().sort((x,y)=>x-y).join(",");
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q.n>0)]??={w,q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,N,checks,words:N**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
