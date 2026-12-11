// Run: node prefix_reset_powerset.js
function step(T,S,b) {
  let z=0;
  T.forEach((row,i)=>{if(S&(1<<i))z|=1<<row[b]});
  return z;
}
function analyse(T, stop=false){
  const init=(1<<T.length)-1, q=[init], path={[init]:""};
  for(const s of q) if(!stop||(s&(s-1))) for(const b of [0,1]){
    const z=step(T,s,b);
    if(!(z in path)){q.push(z);path[z]=path[s]+b;}
  }
  let layer=new Set([init]), tested=new Set(layer);
  for(let n=0;n<12;n++){
    layer=new Set([...layer].filter(s=>!stop||(s&(s-1))).flatMap(s=>[step(T,s,0),step(T,s,1)]));
    for(const z of layer)tested.add(z);
  }
  if(tested.size!==q.length || q.some(z=>!tested.has(z)))throw Error("cross-check");
  return {reachable:q, path, singleton:q.filter(s=>(s&(s-1))===0)};
}
const T=[[0,1],[0,2],[3,0],[0,2]];
const parity=T.flatMap((e,i)=>[0,1].map(p=>e.map((n,b)=>2*n+(p^b))));
const r={baseline:analyse(T), firstReset:analyse(T,true), retainedParity:analyse(parity), twoResets:analyse([[0,1],[0,1]])};
if(r.firstReset.singleton.join()!=="1" || r.baseline.singleton.length!==4 || r.retainedParity.singleton.length!==0 || r.twoResets.singleton.length!==2)throw Error("fixture");
console.log(JSON.stringify(r,null,2));
