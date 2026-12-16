// node check.mjs
function* words(n,a=[0,0,0],w=[]){
 if(w.length===3*n){yield w;return;}
 for(let k=0;k<3;k++)if(a[k]<n){a[k]++;yield* words(n,a,[...w,k]);a[k]--;}
}
const edges=[[0,1],[1,2],[2,0]];
function step(w){
 const c=[0,0,0], d=[0,0,0], by=[];
 for(const x of w){
  for(const [k,[u,v]] of edges.entries()){
   if(x===v)d[k]+=c[u];if(x===u)d[k]-=c[v];
  }
  c[x]++;by.push([...d]);
 }
 return by;
}
function direct(w){
 const d=[0,0,0];
 for(let i=0;i<w.length;i++)for(let j=i+1;j<w.length;j++)
 for(const [k,[u,v]] of edges.entries()){
  if(w[i]===u&&w[j]===v)d[k]++;
  if(w[i]===v&&w[j]===u)d[k]--;
 }
 return d;
}
const names=w=>w.map(k=>'ABC'[k]).join('');
const cyc=d=>d.every(x=>x>0)?1:d.every(x=>x<0)?-1:0;
const checks=[];
for(const n of [3,4]){
 let cycles=0,ties=0,N=0,nPref=0,example=null,coll=null;
 const structural=new Map(), rankOrder=new Set(),medOrder=new Set();
 for(const w of words(n)){
  N++;
  const seq=step(w),d=seq.at(-1),dR=step([...w].reverse()).at(-1);
  if(dR.some((x,k)=>x!==-d[k]))throw Error('reversal');
  for(let i=0;i<w.length;i++){
   if(direct(w.slice(0,i+1)).some((x,k)=>x!==seq[i][k]))throw Error('prefix mismatch');
   nPref++;
  }
  const pos=[0,1,2].map(x=>w.map((k,i)=>k===x?i:-1).filter(t=>t!==-1));
  const sums=pos.map(p=>p.reduce((x,y)=>x+y,0));
  const med=pos.map(p=>p[(n-1)>>1]+p[n>>1]);
  const order=x=>edges.map(([a,b])=>Math.sign(x[b]-x[a])).join();
  rankOrder.add(order(sums));medOrder.add(order(med));
  const C=cyc(d);
  if(C){cycles++;if(!example)example={w:names(w),d,sums,med};}
  if(d.includes(0))ties++;
  const id=[w[0],w.at(-1),...sums].join();
  const colors=structural.get(id)??new Map();
  if(!colors.has(C))colors.set(C,{w:names(w),d,sums,med});
  if(colors.size>1&&!coll)coll=[...colors.values()];
  structural.set(id,colors);
 }
 checks.push({n,N,nPref,cycles,ties,rank_orders:rankOrder.size,median_orders:medOrder.size,summary_cells:structural.size,summary_with_multiple_cycle_states:[...structural.values()].filter(x=>x.size>1).length,example,coll});
}
console.log(JSON.stringify(checks,null,2));
