function bound(known,N){
 const s=known.reduce((a,b)=>a+b,0),m=N-known.length;
 return [s-m,s+m];
}
function inspect(x){
 const k=x.filter(t=>t!==2),[lo,hi]=bound(k,x.length);
 let seen=[Infinity,-Infinity];
 function dfs(i,sum){
  if(i===x.length){seen=[Math.min(seen[0],sum),Math.max(seen[1],sum)];return;}
  if(x[i]===2){dfs(i+1,sum-1);dfs(i+1,sum+1);}else dfs(i+1,sum+x[i]);
 }
 dfs(0,0);
 if(seen[0]!==lo||seen[1]!==hi)throw Error("partial identification");
 const raw=k.reduce((a,b)=>a+b,0);
 return [raw!==0,(lo>0||hi<0)];
}
let nominal=0,robust=0;
for(let i=0;i<4**7;i++){
 let h=i,x=[];for(let j=0;j<7;j++){x.push(h%4-1);h=Math.floor(h/4);}
 const [n,r]=inspect(x);nominal+=n;robust+=r;
}
const base=[[1,.5],[3,-.5],[6,.5]],bad=[...base,[5,-.5]];
const global=q=>q.every((r,i)=>!i||q[i-1][0]<=r[0]);
const eligible=(q,cut)=>global(q.filter(r=>r[0]<cut));
if(!global(base)||global(bad)||!eligible(bad,4))throw Error("future invalidity fixture");
console.log(JSON.stringify({words:4**7,nonzero_seen:nominal,robust_sign:robust,global_gate_future_sensitive:true,as_of_fixture_unchanged:true,examples:[.1,.2,.4].map(m=>({seen_mean:m,coverage_strictly_greater_than:1/(1+Math.abs(m))}))},null,2));