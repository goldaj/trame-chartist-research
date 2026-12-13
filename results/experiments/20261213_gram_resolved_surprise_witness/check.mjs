const y=[1,0,1,0,1,0,1,0], p=[9,2,7,3,1,9,4,6],cells=[[0,2],[1,3],[4,6],[5,7]];
const brier=q=>q.reduce((s,v,i)=>s+(10*y[i]-v)**2,0);
const ranks=q=>q.map((v,i)=>[i,Math.abs(10*y[i]-v)]).sort((a,b)=>b[1]-a[1]||a[0]-b[0]).slice(0,2);
const stat=q=>ranks(q).filter(([i])=>i>=6).reduce((s,[,v])=>s+v,0);
const hist={};let changed=0, exact=0;
for(let mask=0;mask<16;mask++){
  const q=p.slice();
  cells.forEach(([i,j],k)=>{if((mask>>k)&1)[q[i],q[j]]=[q[j],q[i]];});
  if(brier(q)!==brier(p))throw Error("not calibration matched");
  for(const [i,j] of cells)if([q[i],q[j]].sort().join()!==[p[i],p[j]].sort().join())throw Error("not phase/outcome matched");
  if(ranks(q).map(x=>x[1]).join()!==ranks(p).map(x=>x[1]).join())throw Error("big surprises changed");
  hist[stat(q)]=(hist[stat(q)]??0)+1;
  changed+=stat(q)!==stat(p);
  exact+=JSON.stringify(q)===JSON.stringify(p);
}
if(changed===0||exact!==1)throw Error("fixture");
console.log(JSON.stringify({brier_units:brier(p),base:stat(p),changed:changed,total:16,hist}));
