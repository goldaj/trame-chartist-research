function close(w,v){
  const pair=new Map(),sets=[new Set(),new Set()];
  for(let t=2;t<w.length;t++){
    const a=w[t-2],b=w[t],e=v[t-1];
    if(a===b)continue;
    const k=3*Math.min(a,b)+Math.max(a,b);
    if(pair.has(k)&&pair.get(k)!==e)return [0,"veto"];
    pair.set(k,e);sets[t%2].add(k);
    if(pair.size===3&&(pair.get(1)^pair.get(2)^pair.get(5))===1){
      return [t+1,sets.some(s=>s.size===3)?"single":"joint"];
    }
  }
  return [0,"none"];
}
function audit(){
  const A=close([0,0,1,2,2],[0,0,1,0,0]);
  const B=close([0,0,1,1,2,2,0],[0,0,0,0,0,1,0]);
  if(A.join()!=="5,joint"||B.join()!=="7,single")throw Error("fixture");
  if(close([0,0,1,2,2,0],[0,0,1,0,0,1]).join()!==A.join())throw Error("future");
  let out={total:0,counts:{joint:{},single:{}},none:0,veto:0};
  const n=7;
  for(let i=0;i<3**n;i++){
    const w=Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3);
    for(let j=0;j<2**(n-2);j++){
      const v=Array.from({length:n},(_,l)=>(j>>Math.max(l-1,0))&1);
      const [k,s]=close(w,v);
      out.total++;
      if(k)out.counts[s][k]=(out.counts[s][k]??0)+1;else out[s]++;
    }
  }
  if(Object.keys(out.counts.single).some(k=>+k<7))throw Error("one track too early");
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
