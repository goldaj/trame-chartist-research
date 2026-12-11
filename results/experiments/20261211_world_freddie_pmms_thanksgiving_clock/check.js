const E=[["2016-11-23",[394,314,307],[403,325,312]],["2020-11-25",[272,228,285],[272,228,316]]];
const rows=E.map(([d,p,n])=>({release:d,weekday:new Date(d).getUTCDay(),safeHour:new Date(Date.parse(d)+30*3600000).toISOString(),
 change:n.map((x,i)=>x-p[i]),newFixedArm:n[0]-n[2],previousFixedArm:p[0]-p[2]}));
if(rows.some(r=>r.weekday!==3)||rows[1].change.join()!=='0,0,31')throw Error('fixture');
console.log(JSON.stringify(rows));