const X=[
  {t:-4,r:4,published:-3},{t:0,r:7,published:1},{t:4,r:1,published:5},
  {t:8,r:-1,published:9},{t:12,r:2,published:13},{t:16,r:-2,published:17},
  {t:20,r:0,published:21},{t:24,r:-5,published:25},
];
function sumDay(rows, convention, origin){
  const shift=convention==='end'?-4:0, hours=[];
  for(let t=0;t<24;t+=4){
    const same=rows.filter(v=>v.t+shift===t);
    if(same.length!==1 || same[0].published>origin || origin<t+4) return null;
    hours.push(same[0]);
  }
  return {events:hours.length,cumulative:hours.reduce((r,x)=>r+4*x.r,0),
          naiveHourlyRows:hours.flatMap(x=>[x,x,x,x]).length};
}
function assert(x){ if(!x)throw Error('fixture failed'); }
const start=sumDay(X,'start',25),end=sumDay(X,'end',25);
assert(start.events===6 && end.events===6 && start.naiveHourlyRows===24);
assert(start.cumulative===28&&end.cumulative===-20);
assert(sumDay(X,'start',23)===null&&sumDay(X,'end',24)===null);
assert(sumDay(X.filter(v=>v.t!==12),'start',25)===null);
assert(sumDay(X.concat(X[3]),'end',25)===null);
console.log({start,end,earliestStart:sumDay(X,'start',24)!==null,
      earliestEnd:sumDay(X,'end',24)!==null});
