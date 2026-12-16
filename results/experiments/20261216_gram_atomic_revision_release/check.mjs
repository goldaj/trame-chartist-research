const N=9,a=[...Array(N).keys()],bins=new Map();
let n=0,revOnly=0,revOppNew=0,inversion=0,maskedFresh=0,orderSensitive=0,extra=0,fixture=null;
const atomic=rec=>{
 const o=Object.fromEntries(rec);
 return [Math.sign(o.rev-o.old),Math.sign(o.fresh-o.rev)];
};
for(const old of a)for(const rev of a)for(const fresh of a){
 const vals=[["old",old],["rev",rev],["fresh",fresh]];
 const [r,f]=atomic(vals);
 if(atomic(vals.slice().reverse()).join()!==[r,f].join())throw Error("order");
 const d=Math.sign(fresh-old);n++;
 if(r!==0){
  extra++;
  if(r!==d||f!==0)orderSensitive++;
 }
 if(r!==0&&f===0)revOnly++;
 if(r*f<0)revOppNew++;
 if(d*f<0){inversion++;fixture??={old,rev,fresh,d,r,f};}
 if(d===0&&f!==0)maskedFresh++;
 const xs=bins.get(d)||{n:0,set:new Set()};xs.n++;xs.set.add(f);bins.set(d,xs);
}
console.log(JSON.stringify({n,revOnly,revOppNew,inversion,maskedFresh,orderSensitive,extra,fixture,
 net_determines_fresh:[...bins.values()].filter(o=>o.set.size===1).reduce((a,b)=>a+b.n,0)},null,2));
