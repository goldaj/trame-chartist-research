const N=6;
const seq=n=>n===0?[[]]:seq(n-1).flatMap(a=>[-1,0,1].map(x=>[...a,x]));
const ps=seq(N), by=new Map();
for(const a of ps){
 const k=a.filter((x,i)=>i===0||x!==a[i-1]).join(",");
 if(!by.has(k))by.set(k,[]);by.get(k).push(a);
}
const cost=(a,b)=>{
 const d=Array.from({length:N+1},()=>Array(N+1).fill(99));d[0][0]=0;
 for(let i=1;i<=N;i++)for(let j=Math.max(1,i-1);j<=Math.min(N,i+1);j++)
  d[i][j]=(a[i-1]!==b[j-1]?1:0)+Math.min(d[i-1][j],d[i][j-1],d[i-1][j-1]);
 return d[N][N];
};
let components=0, edges=0, implicit=0, prof=0,witness=null, openWords=0;
for(const a of by.values()){
 const m=a.map(x=>a.map(y=>cost(x,y))), seen=new Set();
 for(let i=0;i<a.length;i++){
  if(seen.has(i))continue;
  const Q=[i];seen.add(i);components++;
  for(let i0=0;i0<Q.length;i0++)for(let j=0;j<a.length;j++)if(!seen.has(j)&&m[Q[i0]][j]===0){seen.add(j);Q.push(j);}
  let cnt=0;
  for(let j=0;j<Q.length;j++)for(let k=j+1;k<Q.length;k++){
   const v=m[Q[j]][Q[k]];prof=Math.max(prof,v);if(v===0)edges++;else cnt++;
  }
  implicit+=cnt;if(cnt)openWords+=Q.length;
 }
 for(let j=0;j<a.length&&!witness;j++)for(let k=0;k<a.length&&!witness;k++)for(let i=0;i<a.length&&!witness;i++){
  if(m[j][k]===0&&m[k][i]===0&&m[j][i]>0)witness={A:a[j],B:a[k],C:a[i],AC:m[j][i]};
 }
}
let betweenEdges=0;
for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++)if(ps[i].filter((x,k)=>k===0||x!==ps[i][k-1]).join(",")!==ps[j].filter((x,k)=>k===0||x!==ps[j][k-1]).join(",")&&cost(ps[i],ps[j])===0)betweenEdges++;
if(!witness||betweenEdges)throw Error('fixture');
console.log(JSON.stringify({words:ps.length,components,edges,implicit,prof,witness,openWords,betweenEdges},null,2));
