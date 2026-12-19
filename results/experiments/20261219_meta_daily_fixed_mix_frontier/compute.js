function run(r) {
 const A=Object.keys(r["2020"].ba_pct);
 const e=A.map(k=>({k,x:r["2020"].ba_pct[k],y:r["2021"].ba_pct[k],total:r.all.ba_pct[k]}));
 const ref=e.find(z=>z.k==="TWIN");
 const mix=(a,b,p)=>({k1:a.k,k2:b.k,w1:p,expect2020:p*a.x+(1-p)*b.x,expect2021:p*a.y+(1-p)*b.y,expectTotal:p*a.total+(1-p)*b.total});
 const frontier=[0,.25,.5,1,2].map(loss=>{
   const floor=ref.y-loss;let best=null;
   function take(u){if(u.expect2021+1e-10>=floor&&(!best||u.expect2020>best.expect2020+1e-10))best=u;}
   for(const a of e)take(mix(a,a,1));
   for(const a of e)for(const b of e)if(a.y!==b.y){const w=(floor-b.y)/(a.y-b.y);if(w>0&&w<1)take(mix(a,b,w));}
   if(!best)throw Error('available TWIN');
   for(const a of e)for(const b of e)for(let k=0;k<=100;k++){
     const v=mix(a,b,k/100);
     if(v.expect2021>=floor&&v.expect2020>best.expect2020+1e-9)throw Error('grid contradicts vertices');
   }
   return {loss,floor,...best};
 });
 return {n:[r["2020"].n,r["2021"].n],max2021:Math.max(...e.map(a=>a.y)),maxTotal:Math.max(...e.map(a=>a.total)),frontier};
}
console.log(JSON.stringify(run(JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'))),null,2));
