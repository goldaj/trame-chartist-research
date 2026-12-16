const seeds=[5,23,1021], kinds=['switch','constant'],methods=['count','arrival','event','fast'],rows=[];
const rho=.97;function replay(y,lag,kind,rev){
 const todo=Array.from({length:y.length+32},()=>[]),out=[];
 for(let i=0;i<y.length;i++)todo[i+(kind==='fast'?1:lag[i])].push(i);
 let n=0,s=0;
 for(let t=0;t<y.length;t++){
  if(kind==='arrival'||kind==='event'){n*=rho;s*=rho;}
  for(const i of (rev?[...todo[t]].reverse():todo[t])){
   if(i>=t)throw Error('available in future');
   const w=kind==='event'?rho**(t-i):1;
   n+=w;s+=w*y[i];
  }
  out.push((s+1)/(n+2));
 }
 return out;
}
for(const type of kinds)for(const seed of seeds){
 let u=seed;const r=()=>((u=(Math.imul(1664525,u)+1013904223)>>>0)/4294967296);
 const y=[],lag=[];
 for(let t=0;t<4096;t++){
  y.push(+(r()<(type==='constant'?.5:(Math.floor(t/96)%2?.75:.25))));
  const q=r();lag.push(q<.7?1:q<.9?4:32);
 }
 const mut=y.map((w,i)=>i>=2048?1-w:w);
 for(const tag of methods){
  const A=replay(y,lag,tag,false),B=replay(y,lag,tag,true),C=replay(mut,lag,tag,false);
  if(A.some((a,i)=>Math.abs(a-B[i])>1e-12)||A.slice(0,2049).some((a,i)=>a!==C[i]))throw Error('order or leak');
  const f=(keep)=>{let n=0,bs=0,ok=0; for(let t=192;t<A.length;t++)if(keep(t)){n++;bs+=(A[t]-y[t])**2;ok+=+((A[t]>.5)===Boolean(y[t]));}return {n,brier:bs/n,exact:ok/n};};
  rows.push({type,seed,tag,first:f(t=>t%96<16),all:f(()=>true)});
 }
}
const means=[];
for(const type of kinds)for(const tag of methods){
 const w=rows.filter(x=>x.type===type&&x.tag===tag);
 const f=k=>Object.fromEntries(['brier','exact'].map(a=>[a,w.reduce((s,x)=>s+x[k][a],0)/w.length]));
 means.push({type,tag,first:f('first'),all:f('all')});
}
console.log(JSON.stringify({rows,means},null,2));
