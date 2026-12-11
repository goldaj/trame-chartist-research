// Constructive non-identifiability of initiator volume from the price aggregates.
const prices=[100,102,99,100,101],sizes=[1,4,2,1,3],total=sizes.reduce((a,b)=>a+b);
const side=m=>sizes.reduce((s,n,i)=>s+n*((m&(1<<i))?1:-1),0)/total;
const extremes={min:[0,1],max:[0,-1]};let signs=[0,0,0];
for(let m=0;m<2**sizes.length;m++){
 const d=side(m);
 if(d<extremes.min[1])extremes.min=[m,d];
 if(d>extremes.max[1])extremes.max=[m,d];
 signs[1+Math.sign(d)]++;
}
const mix=(vol,rate)=>vol.reduce((s,v,i)=>s+v*rate[i],0)/vol.reduce((a,b)=>a+b);
const cases=[{v:[2,2,40],r:[.8,.8,-.4]},{v:[2,2,2],r:[.8,.8,-.4]}].map(({v,r})=>({
 volume:v,imbalance:r,weighted:mix(v,r),unweighted:r.reduce((a,b)=>a+b)/r.length,majority:Math.sign(r.reduce((a,b)=>a+Math.sign(b),0)),rescaled:mix(v.map(x=>7*x),r)
}));
if(!(cases[0].weighted<0&&cases[0].unweighted>0)||Math.abs(cases[1].weighted-cases[1].unweighted)>1e-10||cases.some(c=>Math.abs(c.weighted-c.rescaled)>1e-10))throw Error("fixture");
console.log(JSON.stringify({bar:[prices[0],Math.max(...prices),Math.min(...prices),prices.at(-1),total,prices.length],extremes,signs,cases},null,2));
