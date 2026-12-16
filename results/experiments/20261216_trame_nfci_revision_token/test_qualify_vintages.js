const {parse,run}=require('./qualify_vintages');
const csv=(d,rows)=>"observation_date,NFCI_"+d.replaceAll("-","")+"\n"+rows.join("\n");
const dates=["2019-01-03","2019-01-09","2019-01-16","2019-01-24","2019-01-30"];
const F=[
 csv(dates[0],["2018-12-28,-0.60"]),
 csv(dates[1],["2018-12-28,-0.59","2019-01-04,-0.50"]),
 csv(dates[2],["2019-01-04,-0.51","2019-01-11,-0.49"]),
 null,
 csv(dates[4],["2019-01-18,-0.54","2019-01-25,-0.53"])
];
const out=run(dates,d=>{const x=F[dates.indexOf(d)];if(x===null){const e=Error("missing");e.code="ENOENT";throw e}return x});
const x=out.rows[0];
if(out.eligibleRows!==1||x.origin_utc!=="2019-01-18"||x.sign_M!==1||x.sign_R!==-1||x.sign_R_lag!==1)throw Error("wrong causal join");
for(const bad of [
 csv(dates[0],["2018-12-28,.","2018-12-28,-0.60"]),
 csv(dates[0],["2022-01-07,-0.2"]),
 csv("2019-01-02",["2018-12-28,-0.6"])
]){
 let fail=false;try{parse(bad,dates[0])}catch(e){fail=true}if(!fail)throw Error("invalid file accepted");
}
console.log("Passed: causal origin, missing edition, duplicate date, reserve date, wrong vintage.");
