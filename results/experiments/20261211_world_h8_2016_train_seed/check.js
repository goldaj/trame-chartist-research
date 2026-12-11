const E=[["2016-12-02",[["2016-11-02",9109.7,11357.1],["2016-11-09",9120.5,11368.2],["2016-11-16",9121.4,11412.7],["2016-11-23",9123.9,11389.6]]],["2016-12-09",[["2016-11-09",9120.6,11367.8],["2016-11-16",9121.8,11412.7],["2016-11-23",9125.5,11389.1],["2016-11-30",9130.4,11384.5]]],["2016-12-16",[["2016-11-16",9121.9,11412.7],["2016-11-23",9125.5,11389.2],["2016-11-30",9130.5,11384.7],["2016-12-07",9149.3,11395.6]]]],p=x=>100*x[1]/x[2];
let rows=0;const weeks=new Set(),diff=[];
for(let i=0;i<E.length;i++){
 const [r,a]=E[i];a.forEach(x=>{if(x[0]>=r)throw Error('lookahead');weeks.add(x[0]);});
 if(!i)continue;
 const old=E[i-1][1];rows+=a.filter(x=>old.some(y=>x[0]===y[0])).length;
 const y=old.at(-1),x=a.find(q=>q[0]===y[0]);
 diff.push({release:r,newWeek:p(a.at(-1))-p(x),revision:p(x)-p(y)});
}
if(rows!==6||weeks.size!==6||diff.some(x=>x.newWeek<=0)||diff[1].revision>=0)throw Error('fixture');
const out={editions:E.length,week:weeks.size,rows,diff,fit:false};console.log(JSON.stringify(out));