/* node research/trame_parallel/gram_pareto_chronology_gap.js : fixtures only */
const W=5,N=16;
function precede(a,b){return a!==b&&a%4<=b%4&&(a>>2)<=(b>>2)}
function brute(w){
 let t=0;for(let s=1;s<(1<<w.length);s++){
  let ok=true,last=-1,k=0;for(let j=0;j<w.length;j++)if(s>>j&1){if(last>=0&&!precede(last,w[j])){ok=false;break}last=w[j];k++}
  if(ok&&k>t)t=k;
 }
 return t;
}
function audit(){
 const table=new Int8Array(1<<N);let masks=0,checks=0;
 function anywhere(mask){
  if(table[mask])return table[mask];
  const w=Array.from({length:N},(_,i)=>i).filter(x=>mask>>x&1);
  const a=longest(w);
  if(a!==brute(w))throw Error("unordered check");
  masks++;table[mask]=a;return a;
 }
 function longest(w){
  const best=[];let m=0;
  for(let i=0;i<w.length;i++){let p=1;for(let j=0;j<i;j++)if(precede(w[j],w[i]))p=Math.max(p,best[j]+1);best.push(p);m=Math.max(m,p);}
  return m;
 }
 function front(w,verify=false){
  let m=0,seen=false,chrono=0;const best=[];
  for(let i=0;i<w.length;i++){
   m|=1<<w[i];const free=anywhere(m);let p=1;for(let j=0;j<i;j++)if(precede(w[j],w[i]))p=Math.max(p,best[j]+1);
   best.push(p);chrono=Math.max(chrono,p);
   if(verify){checks++;if(brute(w.slice(0,i+1))!==chrono)throw Error("chrono check")}
   if(seen&&free-chrono>=2)return {n:i+1,free,chrono};
   if(free===chrono&&chrono>=2)seen=true;
  }
  return {n:0};
 }
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<N**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>(4*i))&15),q=front(w,id%4093===0);
  counts[q.n]++;rev+=+(q.n!==front(w.slice().reverse()).n);
  if(!witness){
   const key=w.slice().sort((x,y)=>x-y).join(",");
   if(!patterns.has(key))patterns.set(key,[null,null]);
   const g=patterns.get(key);g[+(q.n>0)]??={w,q};
   if(g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
  }
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,N,masks,checks,words:N**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
