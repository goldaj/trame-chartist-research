const pct=(tight,ease,n)=>100*(tight-ease)/n;
const old=pct(0,1,23),current=pct(2,0,23),chartOld=0;
const result={old,current,withinCounts:current-old,chartMixed:current-chartOld,chartCorrection:old-chartOld,roundingDifference:8.70-(-4.35)};
if(Math.abs(result.withinCounts-300/23)>1e-10)throw Error('count calculation');
console.log(JSON.stringify(result,null,2));