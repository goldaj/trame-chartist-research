const E=[["2016-05-06",[["2016-04-06",8786.8,11120],["2016-04-13",8795.8,11143.4],["2016-04-20",8807.7,11179.6],["2016-04-27",8849.8,11164.4]]],["2016-05-13",[["2016-04-13",8795.8,11143.4],["2016-04-20",8807.7,11180.1],["2016-04-27",8845.1,11158.8],["2016-05-04",8848.1,11184.4]]],["2016-05-20",[["2016-04-20",8805.4,11179.2],["2016-04-27",8842.5,11157.7],["2016-05-04",8846.2,11184.7],["2016-05-11",8857,11191.5]]]],p=x=>100*x[1]/x[2];
let rows=0;const weeks=new Set(),diff=[];
for(let i=0;i<E.length;i++){
 const [r,a]=E[i];a.forEach(x=>{if(x[0]>=r)throw Error('lookahead');weeks.add(x[0]);});
 if(!i)continue;
 const old=E[i-1][1];rows+=a.filter(x=>old.some(y=>x[0]===y[0])).length;
 const y=old.at(-1),x=a.find(q=>q[0]===y[0]);
 diff.push({release:r,newWeek:p(a.at(-1))-p(x),revision:p(x)-p(y)});
}
if(rows!==6||weeks.size!==6||diff.map(r=>Math.sign(r.newWeek)).join()!=='-1,1'||diff.some(r=>r.revision>=0))throw Error('fixture');
const out={editions:E.length,week:weeks.size,rows,diff,fit:false};console.log(JSON.stringify(out));