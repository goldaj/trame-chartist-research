const silver=[[184841,68150,25766],[194268,72624,28359]],gold=[[491858,145037,37373],[480127,138546,41754]];
const analyze=([a,b],changes)=>{
 if(b.some((v,i)=>v-a[i]!==changes[i]))throw Error("weekly positions");
 const net=x=>x[1]-x[2],share=x=>100*net(x)/x[0];
 return {netChange:net(b)-net(a),share:[share(a),share(b)],shareChange:share(b)-share(a)};
};
const early=Date.parse("2021-06-18T19:30:00Z"),correct=Date.parse("2021-06-21T19:30:00Z"),h=3600000,d=24*h;
const m={silver:analyze(silver,[9427,4474,2593]),gold:analyze(gold,[-11731,-6491,4381]),
hours:(correct-early)/h,prematureUtcDayOrigins:(Math.ceil(correct/d)-Math.ceil(early/d))};
if(m.hours!==72||m.prematureUtcDayOrigins!==3)throw Error("clock");
console.log(JSON.stringify(m,null,2));
