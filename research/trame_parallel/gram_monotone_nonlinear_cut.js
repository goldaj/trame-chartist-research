function audit() {
  const coords=Array.from({length:16},(_,i)=>[i>>2,i&3]);
  const dirs=[];for(let a=0;a<=7;a++)for(let b=0;b<=7;b++)if(a||b)dirs.push([a,b]);
  const pe=dirs.map(([a,b])=>coords.map(([x,y])=>a*x+b*y));
  function status(ids,M){
    let high=[],low=[];
    for(let i=0;i<ids.length;i++)((M>>i)&1?high:low).push(ids[i]);
    if(!high.length||!low.length)return [true,true];
    const mono=high.every(p=>low.every(q=>coords[p][0]>coords[q][0]||coords[p][1]>coords[q][1]));
    if(!mono)return [false,false];
    return [true,pe.some(d=>Math.min(...high.map(p=>d[p]))>Math.max(...low.map(p=>d[p])))];
  }
  let n=0,mono=0,gap=0,prunable=0,witness=null;
  for(let a=0;a<16;a++)for(let b=a+1;b<16;b++)for(let c=b+1;c<16;c++)for(let d=c+1;d<16;d++){
    const ids=[a,b,c,d];
    for(let m=0;m<16;m++){
      n++;
      const [isMono,lin]=status(ids,m);if(isMono)mono++;
      if(isMono&&!lin){
        gap++;
        if(ids.some((_,i)=>!status(ids.filter((_,j)=>i!==j),(m&((1<<i)-1))|((m>>(i+1))<<i))[1]))prunable++;
        witness??={up:ids.filter((_,j)=>(m>>j)&1).map(i=>coords[i]),down:ids.filter((_,j)=>!((m>>j)&1)).map(i=>coords[i])};
      }
    }
  }
  if(status([3,12,6,9],3).join(",")!=="true,false"||!witness)throw Error("midpoint");
  return {sets:n,monotone:mono,gap,prunable,witness,dirs:dirs.length,midpoint:{up:[[0,3],[3,0]],down:[[1,2],[2,1]]}};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
