function run() {
 const f=new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",hour:"2-digit",hourCycle:"h23"});
 const hours=["2021-07-02","2021-12-01"].map(d=>{
   const offset=Number(f.format(Date.parse(d+"T12:00:00Z")))-12;
   const H=13-offset;
   return {date:d,startUTC:H+":29",endUTC:H+":30"};
 });
 const fixture=[[1,1.04,1.03],[1,.94,.95]].map(([old,newPrev,newNow])=>{
   const raw=Math.log(newNow/old), matched=Math.log(newNow/newPrev), spread=Math.log(newPrev/old);
   if(Math.abs(raw-matched-spread)>1e-12||Math.sign(raw)===Math.sign(matched))throw Error("fixture");
   return {raw_log_points:100*raw,matched_log_points:100*matched,spread_log_points:100*spread};
 });
 return {hours,fixture};
}

console.log(JSON.stringify(run(),null,2));
