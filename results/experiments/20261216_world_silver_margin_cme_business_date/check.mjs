const v={"2021-01-29":{"SI-01":14000},"2021-02-01":{"SI-01":14000,"SI-02":14000},"2021-02-02":{"SI-01":16500,"SI-02":16500}};
const changes=Object.keys(v["2021-02-02"]).map(k=>100*(v["2021-02-02"][k]/v["2021-02-01"][k]-1));
if(changes[0]!==changes[1])throw Error("expiry leads");
console.log(JSON.stringify({businessDates:v,changesPct:changes},null,2));
