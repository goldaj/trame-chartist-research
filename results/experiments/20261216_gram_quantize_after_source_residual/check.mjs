const A=Array.from({length:17},(_,i)=>i-8);
const coarse=x=>Math.abs(x)>3?2*Math.sign(x):Math.sign(x);
const maps={signs:new Map(),binned:new Map(),residual:new Map()};let n=0,sameOpp=0;
for(const x of A)for(const y of A){
 const g=x+y,s=Math.sign,t=s(y);n++;
 if(s(x)===s(g)&&t*s(g)<0)sameOpp++;
 const keys={signs:[s(g),s(x)],binned:[coarse(g),coarse(x)],residual:[s(g),s(g-x)]};
 for(const [k,v] of Object.entries(keys)){
   const b=v.join("|"),z=maps[k].get(b)||{n:0,types:new Set()};
   z.n++;z.types.add(t);maps[k].set(b,z);
 }
}
console.log(JSON.stringify({n,sameOpp,arms:Object.fromEntries(Object.entries(maps).map(([k,ys])=>{
 const exact=[...ys.values()].filter(z=>z.types.size===1).reduce((a,z)=>a+z.n,0);
 return [k,{cells:ys.size,exact,exact_pct:100*exact/n}];}))},null,2));
