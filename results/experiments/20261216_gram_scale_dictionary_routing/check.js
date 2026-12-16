const latent=[-2,-1,1,2], native=[-6,-3,-2,-1,1,2,3,6];
const runs=[], routerRuns=[];
for(const kind of ['stable','independent','opposed'])for(const seed of [11,209,1138]){
 let u=seed;const r=()=>((u=(Math.imul(1664525,u)+1013904223)>>>0)/4294967296);
 let prev=1, prevA=1, prevS=1,logit=0; const lagged=[],routes={fixed:[],online:[],lag16:[]};
 const arms=Object.fromEntries(['physical','local','transfer','delay'].flatMap(a=>[false,true].map(on=>[a+(on?'-online':'-frozen'),{a,on,m:new Map(),out:[[],[]]}])));
 for(let t=0;t<2048;t++){
  const scale=t<1024?1:3, p=(t<1024||kind!=='independent')?.7:0;
  const sticky=r()<p, fresh=latent[Math.floor(r()*4)];
  const z=sticky?(t>=1024&&kind==='opposed'?-prev:prev):fresh, value=scale*z;
  const pred={}; for(const [name,a] of Object.entries(arms)){
   const sc=a.a==='delay'?prevS:scale, opts=a.a==='physical'?native:latent;
   const predictKey=a.a==='physical'?prevA:a.a==='local'?scale+':'+prev:prev;
   const observedKey=a.a==='local'?scale+':'+prev:predictKey;
   const obs=a.a==='physical'?value:z;
   const counts=a.m.get(predictKey)??Array(opts.length).fill(0);
   const denom=counts.reduce((x,y)=>x+y,0)+opts.length;
   const probs=native.map(x=>{const k=opts.indexOf(a.a==='physical'?x:x/sc);return k<0?0:(counts[k]+1)/denom});
   if(t>=1024){
    pred[name]=probs;
    const mode=native[probs.indexOf(Math.max(...probs))];
    const up=probs.slice(4).reduce((x,y)=>x+y,0)>.5;
    const point=[+(mode===value),probs.reduce((s,x,i)=>s+(x-+(native[i]===value))**2,0),+(value>0),+((value>0)===up)];
    a.out[1].push(point);if(t<1056)a.out[0].push(point);
   }
   if(t<1024||a.on){ const c=a.m.get(observedKey)??Array(opts.length).fill(0);c[opts.indexOf(obs)]++;a.m.set(observedKey,c); }
  }
  if(t>=1024){
   const l=pred['local-online'], g=pred['transfer-online'];
   const score=p=>p.reduce((s,x,i)=>s+(x-+(native[i]===value))**2,0);
   const sig=x=>1/(1+Math.exp(-x));
   for(const [key,w] of Object.entries({fixed:.5,online:sig(logit),lag16:sig(lagged[t-1040]??0)})){
    const p=l.map((x,i)=>(1-w)*x+w*g[i]), forecast=native[p.indexOf(Math.max(...p))];
    routes[key].push([+(forecast===value),score(p),+(value>0),+((value>0)===(p.slice(4).reduce((a,b)=>a+b,0)>.5)),w]);
   }
   lagged.push(logit);
   logit=Math.min(4,Math.max(-4,.85*logit+2*(score(l)-score(g))));
  }
  prev=z;prevA=value;prevS=scale;
 }
 const calc=data=>{const n=data.length;const ups=data.filter(x=>x[2]),downs=data.filter(x=>!x[2]);return {n,exact:data.reduce((s,x)=>s+x[0],0)/n,brier:data.reduce((s,x)=>s+x[1],0)/n,balanced:.5*(ups.reduce((s,x)=>s+x[3],0)/ups.length+downs.reduce((s,x)=>s+x[3],0)/downs.length)}};
 for(const [arm,data] of Object.entries(routes)){const summarise=d=>({...calc(d),weight:d.reduce((s,x)=>s+x[4],0)/d.length});routerRuns.push({kind,seed,arm,first32:summarise(data.slice(0,32)),test:summarise(data)});}
 for(const [arm,a] of Object.entries(arms))runs.push({kind,seed,arm,first32:calc(a.out[0]),test:calc(a.out[1])});
}
const means=[];
for(const kind of ['stable','independent','opposed'])for(const arm of [...new Set(runs.map(r=>r.arm))]){
 const rows=runs.filter(r=>r.kind===kind&&r.arm===arm);
 const metric=q=>Object.fromEntries(['exact','brier','balanced'].map(m=>[m,rows.reduce((s,r)=>s+r[q][m],0)/rows.length]));
 means.push({kind,arm,first32:metric('first32'),test:metric('test')});
}
const aggregate=[];
for(const kind of ['stable','independent','opposed'])for(const arm of ['fixed','online','lag16']){
 const rows=routerRuns.filter(r=>r.kind===kind&&r.arm===arm);
 const m=q=>Object.fromEntries(['exact','brier','balanced','weight'].map(k=>[k,rows.reduce((s,x)=>s+x[q][k],0)/rows.length]));
 aggregate.push({kind,arm,first32:m('first32'),test:m('test')});
}
console.log(JSON.stringify({routerRuns,aggregate},null,2));
