// Run with Node.js. Latent activity and mechanical transfers are synthetic.
function audit(){
  const rows=[];
  for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)for(let r=-2;r<=2;r++)
      rows.push({x,y,r,a:x+r,b:y-r});
  const pools=new Map();
  for(const z of rows){
    const k=z.a+":"+z.b;
    if(!pools.has(k))pools.set(k,[]);
    pools.get(k).push(z.x);
  }
  const sigPool=new Map(),symPool=new Map();
  for(const z of rows){
    const u=Math.sign(z.a), w=u+':'+Number(z.r!==0);
    for(const [pool,k] of [[sigPool,u],[symPool,w]]){
      if(!pool.has(k))pool.set(k,new Set());
      pool.get(k).add(Math.sign(z.x));
    }
  }
  let signCert=0;
  let cert=0,netwrong=0,flagcert=0,sumwrong=0,ambiguous=0, example=null;
  for(const z of rows){
    const {x,y,r,a,b}=z, k=a+":"+b, s=a+b;
    const lo=Math.max(-3,a-2,s-3), hi=Math.min(3,a+2,s+3);
    const xs=[...new Set(pools.get(k))].sort((a,b)=>a-b);
    if(xs.length!==hi-lo+1||xs[0]!==lo||xs.at(-1)!==hi)throw Error('bounds');
    const exact=Math.sign(lo)===Math.sign(hi)?Math.sign(lo):null;
    const mirrorLow=Math.max(-3,-a-2,-s-3),mirrorHigh=Math.min(3,-a+2,-s+3);
    if(mirrorLow!==-hi||mirrorHigh!==-lo||s!==x+y)throw Error('symmetry');
    if(exact!==null){cert++;if(Math.sign(x)!==exact)throw Error('certificate');}
    else{
      ambiguous++;
      if(example===null)example={a,b,lo,hi};
    }
    if(symPool.get(Math.sign(a)+':'+Number(r!==0)).size===1)flagcert++;
    if(sigPool.get(Math.sign(a)).size===1)signCert++;
    if(Math.sign(a)!==Math.sign(x))netwrong++;
    if(Math.sign(s)!==Math.sign(x))sumwrong++;
  }
  const exactCells=[...pools.values()].filter(z=>new Set(z.map(Math.sign)).size===1).length;
  return {states:rows.length,distinct_observations:pools.size,certified_cells:exactCells,cert,
      ambiguous,sign_only_wrong:netwrong, sum_used_as_category_sign_wrong:sumwrong,
      signCert,flagcert,example};
}
console.log(JSON.stringify(audit(),null,2));
