function run(){
function paths(vals,n){let q=[[]];for(let j=0;j<n;j++)q=q.flatMap(p=>vals.map(v=>[...p,v]));return q;}
function stats(ds){
 let x=0,h=0,l=0,i=0,j=0;
 for(let k=0;k<ds.length;k++){
  x+=ds[k];
  if(x>h){h=x;i=k+1;}
  if(x<l){l=x;j=k+1;}
 }
 return {x,h,l,ord:Math.sign(i-j)};
}
function formula(p,k,vals){
 const n=6-k,{x,h,l,ord}=p;
 if(!n)return ord;
 if(ord<0&&x+n*Math.max(...vals)<=h)return ord;
 if(ord>0&&x+n*Math.min(...vals)>=l)return ord;
 return null;
}
const ret={};
for(const vals of [[-2,-1,0,1,2],[-1,0,1,2]]){
 const all=paths(vals,6),prefix=Array.from({length:7},()=>new Map());
 for(const z of all){
  const final=stats(z).ord;
  for(let k=0;k<=6;k++){
   const p=z.slice(0,k), key=p.join(",");
   const a=prefix[k].get(key)??{stats:stats(p), orders:new Set()};
   a.orders.add(final);prefix[k].set(key,a);
  }
 }
 let divergent=0,early=0,negativeWitness=0,tests=0;
 for(let k=0;k<=6;k++){
  for(const [key,a] of prefix[k]){
   const exact=a.orders.size===1?[...a.orders][0]:null,y=formula(a.stats,k,vals);
   divergent+=+(exact!==y);tests++;
   if(y!==null||!k||!a.stats.ord)continue;
   const partial=key.split(",").map(Number),end=Array(6-k).fill(a.stats.ord<0?Math.max(...vals):Math.min(...vals));
   if(stats([...partial,...end]).ord===a.stats.ord)throw Error("failing monotone witness");
   negativeWitness++;
  }
 }
 for(const z of all)if([0,1,2,3,4,5].some(k=>formula(stats(z.slice(0,k)),k,vals)!==null))early++;
 ret[vals.join(",")]={paths:all.length,tests,divergent,early,monotone_witness:negativeWitness};
}
return ret;
}
console.log(JSON.stringify(run(),null,2));
