function exactWindow(cs,end,n,step){
 const map=new Map(cs.map(r=>[r.ts,r.v]));
 const req=Array.from({length:n+1},(_,i)=>end-(n-i)*step);
 return req.some(t=>!map.has(t))?null:req.slice(1).map((t,i)=>map.get(t)-map.get(req[i]));
}
function audit(){
 let n=0,poisonTests=0,detectedHoles=0,wrongOpening=0;
 const ends=[-7200,-3600,-120,0];
 for(let day=2;day<19;day++){
  const o=86400*day,ts=Array.from({length:601},(_,i)=>o-3600*6+i*60);
  const x=ts.map((t,i)=>({ts:t,v:i}));const poison=x.map(r=>({...r,v:r.ts>o?r.v+999999:r.v}));
  for(let offset of ends){
   const end=o+offset,d=exactWindow(x,end,60,60),p=exactWindow(poison,end,60,60);
   if(d.length!==60||d.some(v=>v!==1)||p.join(",")!==d.join(","))throw Error("past window");
   const holes=x.filter(r=>r.ts!==end-1800);if(exactWindow(holes,end,60,60)!==null)throw Error("hole");detectedHoles++;
   const shifts=poison.map(r=>({ts:r.ts-60,v:r.v})),q=exactWindow(shifts,end,60,60);
   if(q.some(v=>v!==1))wrongOpening++;
   n++;poisonTests++;
  }
 }
 if(wrongOpening!==17)throw Error("neg control");
 return {pastWindows:n,poisonTests,detectedHoles,wrongOpenReadsTarget:wrongOpening};
}
console.log(JSON.stringify(audit(),null,2));