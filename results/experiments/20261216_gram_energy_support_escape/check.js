const weights=[32,16,8,4,2,1,1,1],C=weights.map((_,i)=>weights.slice(0,i+1).reduce((a,b)=>a+b,0));
const seeds=[17,103,2027], kinds=['stable','null','invert'],runs=[];
for(const kind of kinds)for(const seed of seeds){
 let u=seed;const r=()=>((u=(Math.imul(1664525,u)+1013904223)>>>0)/4294967296);
 const arms=['coarse','fine','hard','soft'].flatMap(k=>[false,true].map(on=>({k,on,F:Array.from({length:32},()=>[0,0]),A:Array.from({length:4},()=>[0,0]),test:[]})));
 for(let i=0;i<2560;i++){
  const g=Math.floor(r()*4),r0=r()*C.at(-1),j=C.findIndex(w=>w>r0);
  const a=g%2?.65:.35, s=(j%2?1:-1)*([0,7].includes(j)?-1:1);
  const m=kind==='null'?0:(i>=512&&kind==='invert'?-1:1);
  const y=+(r()<a+.2*s*m);
  for(const z of arms){
   const f=z.F[g*8+j],q=z.A[g],n=f[0],pFine=(f[1]+1)/(n+2),pCoarse=(q[1]+1)/(q[0]+2);
   const v=z.k==='fine'?1:z.k==='hard'?+(n>=24):z.k==='soft'?n/(n+24):0;
   const p=(1-v)*pCoarse+v*pFine;
   if(i>=512)z.test.push({good:+((p>.5)===Boolean(y)),brier:(p-y)**2,w:v,request:+(z.k!=='coarse'),activated:+(v>0),dense:+(n>=24)});
   if(i<512||z.on){f[0]++;f[1]+=y;q[0]++;q[1]+=y;}
  }
 }
 for(const a of arms){
  const score=d=>Object.fromEntries(['good','brier','w','request','activated','dense'].map(k=>[k,d.reduce((s,x)=>s+x[k],0)/d.length]));
  runs.push({kind,seed,arm:a.k+(a.on?'_online':'_frozen'),head:score(a.test.slice(0,128)),all:score(a.test)});
 }
}
const means=[];
for(const kind of kinds)for(const arm of [...new Set(runs.map(x=>x.arm))]){
 const z=runs.filter(x=>x.kind===kind&&x.arm===arm);
 const agg=f=>Object.fromEntries(Object.keys(z[0][f]).map(k=>[k,z.reduce((a,x)=>a+x[f][k],0)/z.length]));
 means.push({kind,arm,head:agg('head'),all:agg('all')});
}
console.log(JSON.stringify({runs,means},null,2));
