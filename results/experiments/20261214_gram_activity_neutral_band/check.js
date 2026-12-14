function run(events,share,threshold){
 let done=[],mass=0,net=0;
 for(let i=0;i<events.length;i++){
  const [size,dir]=events[i];
  let left=size;
  while(left){
   const delta=share?Math.min(left,threshold-mass):left;
   left-=delta;
   mass+=delta;net+=delta*dir;
   if(mass>=threshold) {done.push([i,mass,net]);mass=0;net=0;}
  }
 }
 if(done.reduce((s,e)=>s+e[1],mass)!==events.reduce((s,e)=>s+e[0],0) || done.reduce((s,e)=>s+e[2],net)!==events.reduce((s,e)=>s+e[0]*e[1],0)) throw new Error('conservation');
 return {done,mass,net};
}
const vals=[];for(let m=1;m<=3;m++)for(let d of [-1,1])vals.push([m,d]);
const stats={};const L=[3,4,5], masks=[0,.2,.25];
for(const l of L)for(const share of [false,true])for(const band of masks){
 const stat={n:0,neutral:0,changedMasks:0,sameNeg:0};
 for(const a of vals)for(const b of vals)for(const c of vals)for(const d of vals){
  const events=[a,b,c,d];const u=run(events,share,l),v=run(events,share,3);
  const enc=x=>x.done.map(([i,m,s])=>[i,Math.abs(s)/m<=band?0:Math.sign(s)]);
  const q=enc(u);
  stat.n+=q.length;stat.neutral+=q.filter(e=>e[1]===0).length;
  stat.changedMasks+=JSON.stringify(q)!==JSON.stringify(enc(v));
  const w=run(events.map(([m,d])=>[m,-d]),share,l);
  const wr=enc(w).map(([i,s])=>[i,-s]);
  if(JSON.stringify(wr)!==JSON.stringify(q))throw Error('symmetry');
 }
 stats[[l,share,band].join('|')]=stat;
}
console.log(JSON.stringify(stats));
