const d=JSON.parse(require("fs").readFileSync(process.argv[2],"utf8"));
const s=a=>a.reduce((x,y)=>x+y,0);
for(const [k,v] of Object.entries(d)){
 const ix=a=>[s(a),(a[2]-a[0])/s(a)];
 const z=[ix(v.risk),ix(v.uncertainty)];
 if(z.some(([t,c],i)=>t!==17||Number(c.toFixed(2))!==v.expected[i]))throw Error("index mismatch "+k);
 console.log(k,JSON.stringify(z));
}
