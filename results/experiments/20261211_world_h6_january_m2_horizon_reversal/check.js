const rows=[
 {r:"2021-01-07",end:"2020-12-28",old:[189765,191801,191970],rep:[189765,191802,191969],new:[190095,191985,190718]},
 {r:"2021-01-14",end:"2021-01-04",old:[190095,191985,190718],rep:[190095,191986,190718],new:[190472,191868,191792]}
];
function audit(){return rows.map(q=>({release:q.r,obs:q.end,ageDays:(Date.parse(q.r)-Date.parse(q.end))/86400000,levels:q.new.map(x=>x/10),
 delta:q.new.map((x,i)=>(x-q.rep[i])/10),pct:q.new.map((x,i)=>100*(x-q.rep[i])/q.rep[i]),revision:q.rep.map((x,i)=>(x-q.old[i])/10)}));}
console.log(JSON.stringify(audit(),null,2));
