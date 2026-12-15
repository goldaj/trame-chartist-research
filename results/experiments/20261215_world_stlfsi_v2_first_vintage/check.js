function run(){
 const stop=Date.parse("2020-03-21T00:00:00Z");
 const start=Date.parse("2020-03-26T00:00:00Z");
 const guard=Date.parse("2020-03-27T00:00:00Z");
 const count=t=>({H1:(t-stop)/3600000,J1:(t-stop)/86400000});
 return {before_date:count(start),before_next_midnight_guard:count(guard)};
}

console.log(JSON.stringify(run(),null,2));
