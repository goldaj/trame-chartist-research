function run(events,share){
 let done=[],mass=0,net=0;
 for(let i=0;i<events.length;i++){
  const [size,dir]=events[i];
  let left=size;
  while(left){
   const delta=share?Math.min(left,3-mass):left;
   left-=delta;
   mass+=delta;net+=delta*dir;
   if(mass>=3) {done.push([i,mass,net]);mass=0;net=0;}
  }
 }
 if(done.reduce((s,e)=>s+e[1],mass)!==events.reduce((s,e)=>s+e[0],0) || done.reduce((s,e)=>s+e[2],net)!==events.reduce((s,e)=>s+e[0]*e[1],0)) throw new Error('conservation');
 return {done,mass,net};
}
const vals=[];for(let m=1;m<=3;m++)for(let d of [-1,1])vals.push([m,d]);
const stats={n:0,diffCount:0,diffSigns:0,diffRest:0,splitEmits:0,atomicEmits:0,stepChecks:0,exact:0,splitZero:0,atomicZero:0};
for(const a of vals)for(const b of vals)for(const c of vals)for(const d of vals){
 const events=[a,b,c,d],u=run(events,true),v=run(events,false);
 const sig=x=>x.done.map(([i,m,s])=>[i,Math.sign(s)]);
 stats.n++;stats.diffCount+=u.done.length!==v.done.length;
 stats.diffSigns+=JSON.stringify(sig(u))!==JSON.stringify(sig(v));
 stats.diffRest+=u.mass!==v.mass||u.net!==v.net;
 stats.exact+=JSON.stringify(u)===JSON.stringify(v);
 for(const [k,s] of [['split',u],['atomic',v]]){
  stats[k+'Emits']+=s.done.length;stats[k+'Zero']+=s.done.filter(x=>x[2]===0).length;
  for(let n=1;n<4;n++){
   const h=run(events.slice(0,n),k==='split');
   if(JSON.stringify(h.done)!==JSON.stringify(s.done.filter(x=>x[0]<n)))throw Error('emission moved backwards');
   stats.stepChecks++;
  }
 }
}
console.log(JSON.stringify(stats));
