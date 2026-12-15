const rows=[[null,13.8,3765],["02",-84.7,3681],["03",-107.5,3574],["04",-18.3,3567]];
const out=rows.slice(1).map(([m,f,h],i)=>({month:m,announcedFlow:f,change:h-rows[i][2],residual:+(h-rows[i][2]-f).toFixed(2),maximumNearestRoundingResidual:1.05}));
if(out.filter(x=>Math.abs(x.residual)>1.05).map(x=>x.month).join()!=="04")throw Error("rounding fixture");
console.log(JSON.stringify(out,null,2));
