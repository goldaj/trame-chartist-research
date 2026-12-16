const A=[-3,-1,1,3],time='time',clock='clock',motion='motion';
const sig=(steps,by)=>{
 const width=v=>by===motion?Math.abs(v.dx):by===time?v.dt:1;
 const total=steps.reduce((s,z)=>s+width(z),0);
 const ends=[0,1,2,3].map(k=>k*total/3);
 const values=[];
 for(let j=0;j<3;j++){
  let t=0,x=0;
  for(const z of steps){
   const w=width(z),l=Math.max(0,Math.min(t+w,ends[j+1])-Math.max(t,ends[j]));
   x+=l/w*z.dx;t+=w;
  }
  values.push(Math.abs(x)<1e-10?0:Math.sign(x));
 }
 return values.join('/');
};
const changes={};const register=new Map();let n=0;
const observe=(xs)=>{
 n++;
 const steps=xs.map(dx=>({dx,dt:1}));
 const split=(which)=>steps.flatMap((z,i)=>which(i)?[{dx:z.dx/3,dt:1/3},{dx:2*z.dx/3,dt:2/3}]:[z]);
 const loop=(which)=>steps.flatMap((z,i)=>which(i)?[{dx:-Math.sign(z.dx),dt:.25},{dx:Math.sign(z.dx),dt:.25},{dx:z.dx,dt:.5}]:[z]);
 const modes={split_all:split(()=>true),split_alternate:split(i=>i%2===0),loop_center:loop(i=>i===2),loop_all:loop(()=>true)};
 const k=xs.reduce((a,b)=>a+b,0), x=register.get(k)??{n:0,regular:new Set(),motion:new Set(),conditional:new Map()};
 x.n++;x.regular.add(sig(steps,time));x.motion.add(sig(steps,motion));
 const T=sig(steps,time),M=sig(steps,motion), G=x.conditional.get(T)??new Set();
 G.add(M);x.conditional.set(T,G);register.set(k,x);
 for(const [m,s] of Object.entries(modes)){
  if(Math.abs(s.reduce((a,b)=>a+b.dx,0)-k)>1e-10)throw Error('wrong endpoint');
  for(const key of [time,clock,motion]){
   const k0=m+':'+key;
   changes[k0]=(changes[k0]??0)+ +(sig(steps,key)!==sig(s,key));
  }
 }
};
const walk=(v=[])=>v.length===6?observe(v):A.forEach(x=>walk([...v,x]));
walk();
const groups=Array.from(register.entries()).map(([endpoint,v])=>({endpoint,n:v.n,time:v.regular.size,motion:v.motion.size,time_endpoint_with_multiple_motion:[...v.conditional.values()].filter(x=>x.size>1).length}));
if(changes["split_all:motion"]||changes["split_alternate:motion"]||changes["split_alternate:time"])throw Error('invariance failed');
console.log(JSON.stringify({n,changes,groups},null,2));
