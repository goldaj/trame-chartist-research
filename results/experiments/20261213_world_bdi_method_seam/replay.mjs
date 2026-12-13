const f=[80,110,110,140];
const w={old:[25,25,25,25],diagnostic:[40,25,25,10],final:[40,30,30,0]};
const fix=Object.fromEntries(Object.entries(w).map(([k,a])=>{
 if(a.reduce((u,v)=>u+v)!==100)throw Error("weights");
 return [k,a.reduce((s,v,i)=>s+v*f[i],0)/100];
}));
const metrics={fixture_level_from_100:fix,change_weight_points:w.final.map((v,i)=>v-w.old[i]),
 calendar_days:(Date.parse("2018-03-01")-Date.parse("2018-01-02"))/86400000};
if(!(fix.old>100&&fix.final<100))throw Error("fixture");
console.log(JSON.stringify(metrics,null,2));
