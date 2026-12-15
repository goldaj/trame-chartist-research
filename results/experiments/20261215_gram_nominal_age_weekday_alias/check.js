function experiment(){
const obs=[7,8,9,10,11,14,15,16,17,18];
const out={plans:0,nominalAgeIdentity:0,alteredOrigins:0,origins:0,plansBreakingAlias:0,changedByWeekday:Array(7).fill(0),distinctAgeWeekdayHistogram:Array(8).fill(0),example:null};
for(let mask=0;mask<1024;mask++){
 const open=(d)=>d%7<=4&&!(obs.includes(d)&&((mask>>obs.indexOf(d))&1));
 const week=new Map();let changed=0;
 for(let d=7;d<21;d++){
 let n=d-1,b=d-1;while(n%7>4)n--;while(!open(b))b--;
 const w=d%7,a=d-n,r=d-b;
 if(a!==1+2*+(w===0)+ +(w===6))throw Error("alias");
 out.nominalAgeIdentity++;out.origins++;
 if(a!==r){changed++;out.changedByWeekday[w]++;}
 if(!week.has(w))week.set(w,[]);
 week.get(w).push(r);
 }
 const distinct=[...week.values()].filter(x=>x[0]!==x[1]).length;
 out.plans++;out.alteredOrigins+=changed;out.plansBreakingAlias+=+(distinct>0);out.distinctAgeWeekdayHistogram[distinct]++;
 if(mask===1)out.example={closed:[7],monday:week.get(0),tuesday:week.get(1)};
}
return out;
}
console.log(JSON.stringify(experiment(), null, 2));
