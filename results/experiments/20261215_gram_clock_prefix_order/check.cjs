function run(){
function paths(vals,n){let q=[[]];for(let j=0;j<n;j++)q=q.flatMap(p=>vals.map(v=>[...p,v]));return q;}
function dates(ds){
 let x=0,h=0,l=0,i=0,j=0;
 for(let k=0;k<ds.length;k++){
  x+=ds[k];
  if(x>h){h=x;i=k+1;}
  if(x<l){l=x;j=k+1;}
 }
 return [i,j];
}
const all=paths([-2,-1,0,1,2],6), prefix=Array.from({length:7},()=>new Map());
for(const p of all){
 const [a,b]=dates(p),pair=7*a+b, order=Math.sign(a-b);
 for(let k=0;k<=6;k++){
  let key=p.slice(0,k).join(",");
  const q=prefix[k].get(key)??{pair:new Set(),order:new Set()};
  q.pair.add(pair);q.order.add(order);prefix[k].set(key,q);
 }
}
const by={order:Array(7).fill(0),pair:Array(7).fill(0),provisional_wrong:Array(7).fill(0),violations:0};
for(const p of all){
 const [a,b]=dates(p),pair=7*a+b, order=Math.sign(a-b);
 const earliest={order:7,pair:7};
 for(let k=0;k<=6;k++){
  const q=prefix[k].get(p.slice(0,k).join(","));
  for(const [name,value] of [["order",order],["pair",pair]]){
   if(q[name].size===1) {
    if(!q[name].has(value))by.violations++;
    earliest[name]=Math.min(earliest[name],k);
   }
  }
  const [u,v]=dates(p.slice(0,k));by.provisional_wrong[k]+=+(Math.sign(u-v)!==order);
 }
 by.order[earliest.order]++;by.pair[earliest.pair]++;
}
return {paths:all.length,counts:by,early_order:all.length-by.order[6],early_pair:all.length-by.pair[6]};
}
console.log(JSON.stringify(run(),null,2));
