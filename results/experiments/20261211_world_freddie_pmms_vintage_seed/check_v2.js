const d=[["2016-12-15",416,337,319,50,50,40],["2016-12-22",430,352,332,50,50,40],["2016-12-29",432,355,330,50,50,50]];
const next=d.map(([date,a,b,c,p1,p2,p3])=>({date,spread30_15_bp:a-b,spread30_arm_bp:a-c,arm_points_hundredths:p3,available:new Date(Date.parse(date)+86400000+6*3600000).toISOString()}));
if(next.map(q=>q.spread30_15_bp).join()!=='79,78,77'||next.map(q=>q.spread30_arm_bp).join()!=='97,98,102')throw Error('fixture');
console.log(JSON.stringify(next));