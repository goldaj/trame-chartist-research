const get=(d,z)=>Number(new Intl.DateTimeFormat("en",{timeZone:z,hour:"2-digit",hourCycle:"h23"}).format(new Date(d)));
let out={};
for(const day of ["2021-01-04","2021-03-15","2021-06-01","2021-11-01","2021-11-08"]){
 const l=Array.from({length:24},(_,h)=>h).find(h=>get(day+"T"+String(h).padStart(2,"0")+":00:00Z","Europe/London")===12);
 const n=Array.from({length:24},(_,h)=>h).find(h=>get(day+"T"+String(h).padStart(2,"0")+":00:00Z","America/New_York")===16);
 out[day]=[l,n,n-l];
}
if(out["2021-03-15"][2]!==8||out["2021-11-08"][2]!==9)throw Error("DST");
console.log(JSON.stringify(out,null,2));
