const editions=[
["jul","2021-08-02T10:00:00-04:00","2021-08-04T10:00:00-04:00",725,720,-26,35],
["aug","2021-09-01T10:00:00-04:00","2021-09-03T10:00:00-04:00",695,696,-30,-24],
["sep","2021-10-01T10:00:00-04:00","2021-10-05T10:00:00-04:00",734,688,39,-8],
["oct","2021-11-01T10:00:00-04:00","2021-11-03T10:00:00-04:00",756,757,22,69],
["nov","2021-12-01T10:00:00-05:00","2021-12-03T10:00:00-05:00",722,757,-34,0]];
function check(){
const rows=editions.map(([m,d,e,x,y,dx,dy])=>({m,manufacturing_utc:new Date(d).toISOString(),services_utc:new Date(e).toISOString(),manufacturing:x/10,services:y/10,gap_hours:(Date.parse(e)-Date.parse(d))/36e5,spread:(y-x)/10,signs:[Math.sign(dx),Math.sign(dy)]}));
return {premature_hours_if_joined_by_first:rows.reduce((z,x)=>z+x.gap_hours,0),different_sign:rows.filter(q=>q.signs[0]!==q.signs[1]).length,opposite_sign:rows.filter(q=>q.signs[0]*q.signs[1]===-1).length,rows};
}
console.log(JSON.stringify(check(),null,2));
