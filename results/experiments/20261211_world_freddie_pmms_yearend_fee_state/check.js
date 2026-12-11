const E=[["2020-12-17",[267,221,279],[70,60,30]],["2020-12-24",[266,219,279],[70,50,20]],["2020-12-31",[267,217,271],[70,70,40]]];
const rows=E.slice(1).map(([d,n,fee],i)=>({date:d,rateDelta:n.map((x,j)=>x-E[i][1][j]),pointsDelta:fee.map((x,j)=>x-E[i][2][j]),safeUTC:new Date(Date.parse(d)+30*3600000).toISOString()}));
if(rows[0].rateDelta[2]!==0||rows[0].pointsDelta[2]!==-10||rows[1].rateDelta[2]!==-8||rows[1].pointsDelta[2]!==20)throw Error('fixture');
console.log(JSON.stringify(rows));