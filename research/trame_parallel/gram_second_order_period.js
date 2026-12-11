function audit() {
  const N=4096, bins=Array(13).fill(0);
  function scan(w){
    let out=Array.from({length:4},()=>[0,0]), one=[[0,0],[0,0]],first=0;
    for(let i=1;i<w.length;i++){
      one[w[i-1]][w[i]]++;
      if(!first&&one[w[i-1]].every(Boolean))first=i+1;
      if(i<2)continue;
      let c=w[i-1],s=2*w[i-2]+c;
      out[s][w[i]]++;
      if(out[s].every(Boolean))return [0,first,s];
      for(let j=0;j<2;j++)for(let q=0;q<2;q++)
        if(out[j][q]>=2&&out[j+2][1-q]>=2)return [i+1,first,2*j+q];
    }
    return [0,first,0];
  }
  let firstCounts=Array(13).fill(0), modes=Array(4).fill(0), witness=null;
  let periods={}, mismatch=0,disagree=0, alternatives={}, ws=null, seen=new Map();
  for(let n=0;n<N;n++){
    let w=Array.from({length:12},(_,i)=>(n>>i)&1);let a=scan(w);
    bins[a[0]]++;firstCounts[a[1]]++;
    if(a[0]){modes[a[2]]++;if(scan(w.map((x,j)=>j<a[0]?x:x^1)).join()!==a.join())throw Error("suffix");witness??=w.slice(0,a[0]);
    const q=w.slice(0,a[0]);let p=1;while(!q.every((x,j)=>j<p||x===q[j-p]))p++;
    const next=q[q.length%p], k=String(p);
    periods[k]=(periods[k]||0)+1;
    const c=q.at(-1),v=q.at(-2),same=[];
    for(let i=2;i<q.length;i++) if(q[i-2]===v&&q[i-1]===c)same.push(q[i]);
    if(!same.length) mismatch++;else if(same.some(u=>u!==next))disagree++;
    let id=[a[0],a[2]].join("|"),old=seen.get(id);
    if(!ws&&old&&old.period!==p)ws=[old,{prefix:q,period:p,next}];
    if(!old)seen.set(id,{prefix:q,period:p,next});
    let key=[p,next].join("|");alternatives[key]=(alternatives[key]||0)+1;}
  }
  if(scan([0,0,1,0,0,1,0,0])[0]!==8||!witness)throw Error("fixture");
  return {words:N,bins,periods,mismatch,disagree,alternatives,ws,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
