function *corners(x,a=[]) {
 if(a.length===x.length){yield a;return;}
 for(const j of [-1,1])yield* corners(x,[...a,x[a.length]+j]);
}
const sum=x=>x.reduce((a,b)=>a+b,0);
const ratio=x=>1-Math.abs(sum(x))/sum(x.map(Math.abs));
function evalbox(x) {
 if(x.some(v=>Math.abs(v)<=1))throw Error("sign ambiguity outside scope");
 const z=[...corners(x)], r=z.map(ratio), n=z.map(sum);
 return {net:sum(x),naive:ratio(x),lo:Math.min(...r),hi:Math.min(...n)<=0&&Math.max(...n)>=0?1:Math.max(...r)};
}
const out={same_net_flat:evalbox([4,4,4]),same_net_robust:evalbox([20,-10,2]),
 fragile:evalbox([9,-4,2]),interior_zero:evalbox([-4,3,2])};
const cut=xs=>xs.findIndex(x=>evalbox(x).lo>.5)+1;
if(out.same_net_flat.net!==out.same_net_robust.net||out.fragile.naive<=.5||out.fragile.lo>.5||
 out.same_net_robust.lo<=.5||out.interior_zero.hi!==1||
 cut([[9,-4,2],[20,-10,2],[4,4,4]])!==2)throw Error("fixture");
console.log(JSON.stringify(out,null,2));
