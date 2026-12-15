// Run with Node.js. Light exhaustive check of a synthetic grammar.
function make(p,v){
  const present=2*(p<8)+(v<8);
  const a=Math.min(p,v),q={order:p===v?0:p<v?1:2, late:a===8?null:Number(a>=4),
    near:present===3?Number(Math.abs(p-v)<=1):null};
  const bits={halves:2*Number(p>=4)+Number(v>=4), order:present===3?q.order:3,
    earliest_tie:2*Number(a>=4)+Number(p===v&&p<8)};
  return {p,v,present,q,bits};
}
function run(){
  const rows=[];
  for(let p=0;p<=8;p++) for(let v=0;v<=8;v++) rows.push(make(p,v));
  for(const z of rows){
    const sw=make(z.v,z.p), rv=make(z.p<8?7-z.p:8,z.v<8?7-z.v:8);
    if(sw.q.near!==z.q.near||sw.q.late!==z.q.late||rv.q.near!==z.q.near)throw Error('symmetry');
    if(z.present===3&&z.q.order&&[sw.q.order,rv.q.order].some(w=>w!==3-z.q.order))throw Error('order');
  }
  const metrics={};
  for(const enc of Object.keys(rows[0].bits)){
    metrics[enc]={};
    for(const k of Object.keys(rows[0].q)){
      const cells=new Map(), sample=rows.filter(z=>z.q[k]!==null);
      for(const z of sample){
        const m=z.present+":"+z.bits[enc];
        if(!cells.has(m))cells.set(m,[]);
        cells.get(m).push(z);
      }
      let certified=0,ambiguous=0,example=null;
      for(const set of cells.values()){
        const b=set.find(z=>z.q[k]!==set[0].q[k]);
        if(b){
          ambiguous++;
          if(!example)example=[set[0],b].map(z=>[[z.p,z.v],z.q[k]]);
        }else certified+=set.length;
      }
      metrics[enc][k]={certified,n:sample.length,ambiguous,example};
    }
  }
  const complete=rows.filter(z=>z.present===3);
  const same=complete.filter(z=>Math.floor(z.p/4)===Math.floor(z.v/4));
  return {states:rows.length, same_half:same.length, same_half_not_simultaneous:same.filter(z=>z.p!==z.v).length, metrics};
}
console.log(JSON.stringify(run(),null,2));
