function experiment(){
const closed=["2020-12-25","2021-01-01","2021-01-18","2021-02-15","2021-04-02","2021-05-31","2021-07-05","2021-09-06","2021-11-25","2021-12-24"];
const early=["2020-12-24","2021-11-26"];const june=["2021-06-18","2021-06-21"];
const step=86400000,t0=Date.parse("2021-01-01"),last=Date.parse("2021-12-31")/step;
const date=(j)=>new Date(j*step).toISOString().slice(0,10),wd=(j)=>(j+4)%7;
const off=j=>closed.includes(date(j)),weekday=j=>wd(j)!==0&&wd(j)!==6;
const checked={n:0,sessions:0,weekdays:0,closed:closed.slice(1),early:early.slice(1),june,nominalHistogram:{},plannedHistogram:{},different:[]};
for(let t=t0/step;t<=last;t++){
 const w=weekday(t);if(w)checked.weekdays++;if(w&&!off(t))checked.sessions++;
 let i=t-1;while(!weekday(i))i--;
 let j=i;while(!weekday(j)||off(j))j--;
 let n=t-i,m=t-j;
 checked.nominalHistogram[n]=(checked.nominalHistogram[n]??0)+1;
 checked.plannedHistogram[m]=(checked.plannedHistogram[m]??0)+1;
 checked.n++;if(n!==m)checked.different.push({dateUTC:date(t),nominalAge:n,plannedAge:m,priorPlanned:date(j)});
}
if(june.some(d=>off(Date.parse(d)/step)))throw Error("Juneteenth was open Nasdaq 2021");
return checked;
}
console.log(JSON.stringify(experiment(), null, 2));
