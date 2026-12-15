function run(){
 const x=[-4,-2,0,2,4], modes=['net','gross','max','mask'];
 const maps=Object.fromEntries(modes.map(k=>[k,new Map()]));
 function describe(v){
    const net=v.reduce((a,b)=>a+b,0),gross=v.reduce((a,b)=>a+Math.abs(b),0),max=Math.max(...v.map(Math.abs));
    const mask=v.map(a=>Math.abs(a)>=4?Math.sign(a):0);
    return {net,gross,max,mask,fire:Math.abs(net)>=4||max>=4};
 }
 const a=describe([4,-4,0,0,0]),b=describe([-4,4,0,0,0]),z=describe([0,0,0,0,0]);
 if(a.net!==z.net||!a.fire||z.fire||JSON.stringify(a.mask)===JSON.stringify(b.mask)||a.gross!==b.gross||a.max!==b.max)throw Error('fixture');
 let total=0,zeros=0,zeroEvent=0,netBelow=0,masked=0,events=0;
 for(const p of x)for(const q of x)for(const r of x)for(const s of x)for(const t of x){
  const u=describe([p,q,r,s,t]);total++;events+=u.fire; zeros+=u.net===0;
  zeroEvent+=u.net===0&&u.fire;netBelow+=Math.abs(u.net)<4;masked+=Math.abs(u.net)<4&&u.fire;
  let keys={net:[u.net],gross:[u.net,u.gross],max:[u.net,u.max],mask:[u.net,u.mask]};
  for(const k of modes){
    let m=maps[k],w=JSON.stringify(keys[k]);if(!m.has(w))m.set(w,{n:0,events:new Set(),profiles:new Set()});
    const v=m.get(w);v.n++;v.events.add(u.fire);v.profiles.add(JSON.stringify(u.mask));
  }
 }
 if(total!==3125)throw Error('size');
 return {total,events,zeros,zeroEvent,netBelow,masked,modes:Object.fromEntries(modes.map(k=>{
    const a=maps[k],v=[...a.values()],amb=v.filter(x=>x.events.size>1),pr=v.filter(x=>x.profiles.size>1);
    return [k,{alphabet:a.size,fixedBits:Math.ceil(Math.log2(a.size)),eventAmbiguousGroups:amb.length,eventAmbiguousHistories:amb.reduce((s,x)=>s+x.n,0),regionalAmbiguousGroups:pr.length}];
 }))};
}

console.log(JSON.stringify(run(),null,2));
