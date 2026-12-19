// node clock.js
for(const [date,offset] of [["2021-01-15","-08:00"],["2021-07-15","-07:00"]]){
 const nominal=date+"T00:00:00Z";
 const fixed=new Date(date+"T17:00:00-08:00");
 const civil=new Date(date+"T17:00:00"+offset);
 if(+fixed<=Date.parse(nominal) || +civil<=Date.parse(nominal)) throw Error("non-causality test");
 console.log(date,fixed.toISOString(),civil.toISOString());
}