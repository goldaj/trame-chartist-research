const E=[["2020-11-25",272,228,316],["2020-12-03",271,226,286],["2020-12-10",271,226,279],["2020-12-17",267,221,279]];
const rows=E.map(([d,a,b,c],i)=>({date:d,rank:i===2?'next_release_previous_value_cross_check':'original',safeAvailable:new Date(Date.parse(d)+30*3600000).toISOString(),
 spread30_15_bp:a-b,spread30_arm_bp:a-c,moveFromLast:i?[a-E[i-1][1],b-E[i-1][2],c-E[i-1][3]]:null}));
if(rows.map(x=>x.spread30_arm_bp).join()!=='-44,-15,-8,-12')throw Error('fixture');
console.log(JSON.stringify(rows));