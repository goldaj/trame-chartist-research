"use strict";
const win=t=>Math.floor(t/12)%2;
function run(delay) {
 const queue=Array.from({length:96},(_,t)=>({t,at:t+delay(t)})).sort((a,b)=>a.at-b.at||a.t-b.t);
 let pos=0,latest=-1,freshest=-1,rollback=0,ignored=0,different=0;
 const good=Array.from({length:3},()=>[0,0]), total=[0,0];
 for(let t=0;t<96;t++){
   while(pos<queue.length && queue[pos].at<t){
     const u=queue[pos++].t;
     if(u<latest)rollback++;
     latest=u;
     if(u<freshest)ignored++;
     else freshest=u;
   }
   const y=t%2;
   total[y]++;
   const picks=[latest<0?0:win(latest),freshest<0?0:win(freshest),0];
   if(picks[0]!==picks[1]) different++;
   for(let i=0;i<3;i++) if(picks[i]===win(t)) good[i][y]++;
 }
 return {good,total,balanced:good.map(x=>(x[0]/total[0]+x[1]/total[1])/2),rollback,ignored,different};
}
const constant=run(()=>1),variable=run(t=>t%4===0?7:1);
if(constant.different||constant.rollback||constant.ignored) process.exitCode=1;
console.log(JSON.stringify({constant,variable}));
