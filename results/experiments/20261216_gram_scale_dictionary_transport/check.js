const latent=[-2,-1,1,2], native=[-6,-3,-2,-1,1,2,3,6];
const runs=[];
for(const kind of ['stable','independent','opposed'])for(const seed of [11,209,1138]){
 let u=seed;const r=()=>((u=(Math.imul(1664525,u)+1013904223)>>>0)/4294967296);
 let prev=1, prevA=1, prevS=1;
 const arms=Object.fromEntries(['physical','local','transfer','delay'].flatMap(a=>[false,true].map(on=>[a+(on?'-online':'-frozen'),{a,on,m:new Map(),out:[[],[]]}])));
 for(let t=0;t<2048;t++){
  const scale=t<1024?1:3, p=(t<1024||kind!=='independent')?.7:0;
  const sticky=r()<p, fresh=latent[Math.floor(r()*4)];
  const z=sticky?(t>=1024&&kind==='opposed'?-prev:prev):fresh, value=scale*z;
  for(const a of Object.values(arms)){
   const sc=a.a==='delay'?prevS:scale, opts=a.a==='physical'?native:latent;
   const predictKey=a.a==='physical'?prevA:a.a==='local'?scale+':'+prev:prev;
   const observedKey=a.a==='local'?scale+':'+prev:predictKey;
   const obs=a.a==='physical'?value:z;
   const counts=a.m.get(predictKey)??Array(opts.length).fill(0);
   const denom=counts.reduce((x,y)=>x+y,0)+opts.length;
   const probs=native.map(x=>{const k=opts.indexOf(a.a==='physical'?x:x/sc);return k<0?0:(counts[k]+1)/denom});
   if(t>=1024){
    const mode=native[probs.indexOf(Math.max(...probs))];
    const up=probs.slice(4).reduce((x,y)=>x+y,0)>.5;
    const point=[+(mode===value),probs.reduce((s,x,i)=>s+(x-+(native[i]===value))**2,0),+(value>0),+((value>0)===up)];
    a.out[1].push(point);if(t<1056)a.out[0].push(point);
   }
   if(t<1024||a.on){ const c=a.m.get(observedKey)??Array(opts.length).fill(0);c[opts.indexOf(obs)]++;a.m.set(observedKey,c); }
  }
  prev=z;prevA=value;prevS=scale;
 }
 const calc=data=>{const n=data.length;const ups=data.filter(x=>x[2]),downs=data.filter(x=>!x[2]);return {n,exact:data.reduce((s,x)=>s+x[0],0)/n,brier:data.reduce((s,x)=>s+x[1],0)/n,balanced:.5*(ups.reduce((s,x)=>s+x[3],0)/ups.length+downs.reduce((s,x)=>s+x[3],0)/downs.length)}};
 for(const [arm,a] of Object.entries(arms))runs.push({kind,seed,arm,first32:calc(a.out[0]),test:calc(a.out[1])});
}
const means=[];
for(const kind of ['stable','independent','opposed'])for(const arm of [...new Set(runs.map(r=>r.arm))]){
 const rows=runs.filter(r=>r.kind===kind&&r.arm===arm);
 const metric=q=>Object.fromEntries(['exact','brier','balanced'].map(m=>[m,rows.reduce((s,r)=>s+r[q][m],0)/rows.length]));
 means.push({kind,arm,first32:metric('first32'),test:metric('test')});
}
console.log(JSON.stringify({runs,means,delay_affected_per_seed:1}, null, 2));
