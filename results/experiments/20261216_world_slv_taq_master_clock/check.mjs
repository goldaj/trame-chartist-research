const times=["2021-01-29","2021-07-07"], result={};
for(const day of times){
 const isWinter=day.includes("-01-");
 const loc=isWinter?"-05:00":"-04:00";
 const f=h=>new Date(day+"T"+h+":00"+loc).toISOString();
 result[day]={usual_master:f("20:30"),deadline_master:f("21:00")};
}
console.log(JSON.stringify(result,null,2));
