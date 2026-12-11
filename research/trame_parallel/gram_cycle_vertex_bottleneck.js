function audit() {
  const edges=[];for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j)edges.push([i,j]);
  const keep=Array.from({length:4},(_,v)=>edges.reduce((m,[a,b],j)=>m|((a!==v&&b!==v)?1<<j:0),0));
  const cyclic=mask=>{
    let rows=[0,0,0,0];for(let j=0;j<12;j++)if(mask&(1<<j)){const [a,b]=edges[j];rows[a]|=1<<b;}
    for(let k=0;k<4;k++)for(let i=0;i<4;i++)if(rows[i]&(1<<k))rows[i]|=rows[k];
    return rows.some((r,i)=>r&(1<<i));
  };
  const repairs=mask=>[keep.flatMap((m,i)=>cyclic(mask&m)?[]:[i]),edges.flatMap((e,j)=>(mask&(1<<j))&&!cyclic(mask^(1<<j))?[e]:[])];
  const target=mask=>{if(!cyclic(mask))return -1;let [vs,es]=repairs(mask);return vs.length===1&&es.length===0?vs[0]:-1;};
  const lut=Array.from({length:4096},(_,m)=>target(m));
  let byEdges=Array(13).fill(0), onlyLong=0, matched=null, seen=new Map();
  const chosen=m=>edges.filter((_,e)=>m&(1<<e));
  for(let m=0;m<4096;m++){
    const es=chosen(m),du=Array(4).fill(0),dv=du.slice();
    for(let [a,b] of es){du[a]++;dv[b]++;}
    const recipro=es.filter(([a,b])=>es.some(([c,d])=>a===d&&b===c)).length/2;
    const k=du.slice().sort().join("")+"|"+dv.slice().sort().join("")+"|"+recipro;
    if(cyclic(m)){
      const old=seen.get(k),a=lut[m]>=0;
      if(!matched&&old!==undefined&&a!==(lut[old]>=0))matched=[{graph:chosen(old),pivot:lut[old]},{graph:es,pivot:lut[m]}];
      if(old===undefined)seen.set(k,m);
    }
    if(lut[m]>=0){byEdges[es.length]++;if(!recipro)onlyLong++;}
  }
  const toMask=es=>es.reduce((m,[a,b])=>m|(1<<edges.findIndex(([c,d])=>a===c&&b===d)),0);
  const witness=[[0,1],[1,0],[0,2],[2,0]], m=toMask(witness);
  if(lut[m]!==0||lut[toMask(witness.slice(0,3))]>=0||!matched)throw Error("witness");
  return {graphs:4096,byEdges,onlyLong,matched,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
