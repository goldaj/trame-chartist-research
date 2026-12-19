// node gate.js FILE.json; emits only counts
const go=(rows)=>{
 const low=Date.parse("2021-11-01T00:00:00Z"),high=Date.parse("2021-11-08T00:00:00Z");
 if(!Array.isArray(rows)||rows.length!==21)throw Error("coverage");
 for(const [i,row] of rows.entries()){
   const t=Date.parse(row.timestamp);
   if(row.symbol!=="XBTUSD"||t<low||t>=high||t!==low+(4+8*i)*3600000)throw Error("clock");
 }
 if(rows.some(r=>typeof r.fundingRate!=="number"||!Number.isFinite(r.fundingRate)))throw Error("type");
 return {rows:rows.length};
};
if(typeof process!=="undefined"&&process.argv[2]) console.log(JSON.stringify(go(JSON.parse(require("fs").readFileSync(process.argv[2],"utf-8")))));
else {
 const low=Date.parse("2021-11-01T00:00:00Z");
 const x=Array.from({length:21},(_,i)=>({symbol:"XBTUSD",timestamp:new Date(low+(4+8*i)*3600000).toISOString(),fundingRate:0}));
 if(go(x).rows!==21)throw Error("fixture");
 let n=0;
 for(const invalid of [x.slice(1),[x[1],...x.slice(1)],[{...x[0],fundingRate:"0"},...x.slice(1)]]){
   try{go(invalid)}catch{n++;}
 }
 if(n!==3)throw Error("invalid passed");
 console.log("4 contrôles synthétiques ok");
}