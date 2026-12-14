const schedules=[[1,1,1,1,1,1,1,1],[4,2,2],[2,2,4]];
const first=(s,indices)=>indices.find(i=>Math.abs(s[i])>=3)??-1;
const out=schedules.map(schedule=>({schedule,paths:6561,firstPassages:0,delayed:0,delayHistogram:{},endpointMisses:0,endpointWrongSign:0,endpointLater:0}));
for(let k=0;k<6561;k++){
 let w=k,s=[],z=0;
 for(let i=0;i<8;i++){z+=w%3-1;w=Math.floor(w/3);s.push(z);}
 const j=first(s,[0,1,2,3,4,5,6,7]);
 for(const x of out){
   let end=-1;const ends=x.schedule.map(n=>end+=n);
   const deadlines=s.map((_,i)=>ends.find(e=>e>=i));
   const b=first(s,ends);
   if(j<0){if(b>=0)throw Error('false endpoint token');continue;}
   const arrival=deadlines[j], release=ends.find(e=>first(s,Array.from({length:e+1},(_,i)=>i))>=0);
   if(arrival!==release||arrival!==Math.max(...deadlines.slice(0,j+1))) throw Error('prefix availability');
   x.firstPassages++; if(arrival>j)x.delayed++;
   x.delayHistogram[arrival-j]=(x.delayHistogram[arrival-j]??0)+1;
   if(b<0)x.endpointMisses++;
   else{if(b<arrival)throw Error('endpoint earlier than available prefix');x.endpointLater+=+(b>arrival);x.endpointWrongSign+=+(Math.sign(s[b])!==Math.sign(s[j]));}
 }
}
console.log(JSON.stringify(out,null,2));
