// Run with Node.js. Exact tiny enumeration, no source dependency.
const sign=x=>Math.sign(x)||0, N=8;
function row(p){
  let k=0,net=p.reduce((a,b)=>a+b,0);
  const x=p.slice(0,-1).map((v,i)=>N*(k+=v)-(i+1)*net);
  const mask=z=>Number(z.some(y=>y>0))+2*Number(z.some(y=>y<0));
  const maskAll=mask(x), peak=Math.max(0,...x), trough=Math.min(0,...x);
  const order=maskAll===0?0:maskAll!==3?3:(x.indexOf(peak)<x.indexOf(trough)?1:2);
  return {p,net,tok:{area:1+sign(x.reduce((a,b)=>a+b,0)),mask:maskAll,
    even:mask(x.filter((v,i)=>i%2===1)),order},
    q:{both:Number(maskAll===3),first:sign(x.find(v=>v!==0)||0),
       dominant:sign(peak+trough),area:sign(x.reduce((a,b)=>a+b,0))}};
}
function run(){
  const rows=[];
  for(let id=0;id<3**N;id++){
    let t=id;
    rows.push(row(Array.from({length:N},()=>{const v=t%3-1;t=Math.floor(t/3);return v;})));
  }
  for(const z of rows){
    const r=row(z.p.map(x=>-x)),f=row([...z.p].reverse());
    if(r.net!==-z.net||f.net!==z.net||r.q.area!==-z.q.area||f.q.area!==-z.q.area||
       r.q.dominant!==-z.q.dominant||f.q.dominant!==-z.q.dominant||
       r.q.first!==-z.q.first||f.q.both!==z.q.both||r.q.both!==z.q.both) throw Error('symmetry');
  }
  const metrics={};
  for(const enc of ['area','mask','even','order']){
    const cells=new Map();
    for(const z of rows){
      const key=z.net+':'+z.tok[enc];
      if(!cells.has(key)) cells.set(key,[]);
      cells.get(key).push(z);
    }
    const result={};
    for(const k of Object.keys(rows[0].q)){
      let exact=0,collisionCells=0,example=null;
      for(const set of cells.values()){
        const a=set.find(x=>x.q[k]!==set[0].q[k]);
        if(!a)exact+=set.length;
        else{
          collisionCells++;
          if(!example) example=[set[0],a].map(b=>({p:b.p,answer:b.q[k]}));
        }
      }
      result[k]={exact,collisionCells,example};
    }
    metrics[enc]={cells:cells.size,result};
  }
  const missed=rows.filter(z=>z.tok.even!==z.tok.mask);
  if(!missed.length)throw Error('missing decimation witness');
  return {n:rows.length, missed:missed.length, missedExample:missed[0],metrics};
}
console.log(JSON.stringify(run(),null,2));
