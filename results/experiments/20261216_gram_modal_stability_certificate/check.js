function supports(total,n){
 if(n===1)return [[total]];
 return Array.from({length:total+1},(_,i)=>supports(total-i,n-1).map(v=>[i,...v])).flat();
}
const result={};
for(const K of [2,3]){
 const tos=supports(10,K);
 const support=tos.map(x=>{
  const feasible=tos.filter(z=>z.every((v,i)=>Math.abs(v-x[i])<=1)).map(z=>Math.max(...z));
  return {reference:Math.max(...x),lo:Math.min(...feasible),hi:Math.max(...feasible)};
 });
 result[K]={n:tos.length,tests:0,safe:0,identified:0,worstThreshold:K/(K+1)};
 for(const p of [30,45,55,65,75,85])for(const u of support)for(const d of support){
  const q=100-p;
  const certUp=p*Math.max(u.reference-1,10/K)>q*Math.min(10,d.reference+1)+1e-10;
  const certDown=q*Math.max(d.reference-1,10/K)>p*Math.min(10,u.reference+1)+1e-10;
  const certainUp=p*u.lo>q*d.hi,certainDown=q*d.lo>p*u.hi;
  if((certUp&&!certainUp)||(certDown&&!certainDown))throw Error("false bound");
  if((p>result[K].worstThreshold*100&&!certainUp)||(q>result[K].worstThreshold*100&&!certainDown))throw Error("bad theoretical threshold");
  result[K].tests++;
  result[K].safe+=+(certUp||certDown);
  result[K].identified+=+(certainUp||certainDown);
 }
}
console.log(JSON.stringify(result,null,2));
