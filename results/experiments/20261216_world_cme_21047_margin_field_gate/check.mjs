const r=[[22000,25000],[3300,3700],[30,35],[25,30],[20,25]],names=["SGC","SGU","volscan_4","volscan_5_to_8","volscan_9_plus"];
const result=Object.fromEntries(r.map(([prev,next],i)=>[names[i],{diff:next-prev,relativePct:100*(next/prev-1)}]));
if(result.volscan_4.diff!==5||result.SGC.diff!==3000||result.SGU.diff!==400)throw Error("typed variants");
console.log(JSON.stringify(result,null,2));
