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
  let byCount={}, witness=null, seen2=new Map(), rank=Array(4).fill(0);
  const index=(i,j)=>edges.findIndex(([a,b])=>a===i&&b===j);
  const dirs=[];
  for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)for(let c=b+1;c<4;c++)
    dirs.push([a,b,c],[a,c,b]);
  const chosen=m=>edges.filter((_,e)=>m&(1<<e));
  for(let m=0;m<4096;m++){
    const es=chosen(m),du=Array(4).fill(0),dv=du.slice();
    for(let [a,b] of es){du[a]++;dv[b]++;}
    const recipro=es.filter(([a,b])=>es.some(([c,d])=>a===d&&b===c)).length/2;
    const k=du.slice().sort().join("")+"|"+dv.slice().sort().join("")+"|"+recipro;
    const p=lut[m];if(p<0)continue;
    rank[p]++;
    const tri=dirs.filter(([a,b,c])=>[index(a,b),index(b,c),index(c,a)].every(j=>m&(1<<j))).length;
    const r=recipro+"|"+tri;byCount[r]=(byCount[r]||0)+1;
    const k2=es.length+"|"+p+"|"+recipro;
    const old=seen2.get(k2);
    if(!witness&&old&&old.tri!==tri)witness=[old,{es,tri,p,recipro}];
    if(!old)seen2.set(k2,{es,tri,p,recipro});
  }
  if(!witness)throw Error("triangles may be redundant");
  return {graphs:4096,byCount,rank,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
