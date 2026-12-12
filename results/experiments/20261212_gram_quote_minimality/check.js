const quotes=[];
for(let b=0;b<=3;b++) for(let a=b;a<=3;a++) quotes.push([b,a]);
function cuts(path,contract){
  let anchor=path[0], mask=0;
  for(let i=1;i<path.length;i++){
    const q=path[i];
    if(q[0]>anchor[1]||q[1]<anchor[0]){mask|=1<<(i-1);anchor=q}
    else if(contract)anchor=[Math.max(anchor[0],q[0]),Math.min(anchor[1],q[1])];
  }
  return mask;
}
function feasible(path,mask){
  let lo=path[0][0], hi=path[0][1], segments=1;
  for(let j=1;j<path.length;j++){
    const [b,a]=path[j];
    if(mask&(1<<(j-1))){segments++;lo=b;hi=a}
    else {lo=Math.max(lo,b);hi=Math.min(hi,a)}
    if(lo>hi)return 99;
  }
  return segments;
}
const stats={paths:0,tests:0,greedyOK:0,fixedInfeasible:0,fixedFeasibleButSuboptimal:0,greedySegments:0,fixedEmittedSegments:0}; let first=null;
for(const a of quotes)for(const b of quotes)for(const c of quotes)for(const d of quotes)for(const e of quotes){
  const p=[a,b,c,d,e];let opt=99;
  for(let m=0;m<16;m++){opt=Math.min(opt,feasible(p,m));stats.tests++}
  const i=cuts(p,true), f=cuts(p,false);
  const x=feasible(p,i),y=feasible(p,f);
  if(x!==opt)throw Error('not optimal');
  stats.paths++;stats.greedyOK++;stats.greedySegments+=x;
  stats.fixedEmittedSegments+=1+(f&1)+((f>>1)&1)+((f>>2)&1)+((f>>3)&1);
  if(y===99){stats.fixedInfeasible++;if(!first)first={p,f,i}}
  else if(y>opt)stats.fixedFeasibleButSuboptimal++;
}
console.log(JSON.stringify({stats,first},null,2));