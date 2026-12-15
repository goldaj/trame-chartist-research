function experiment(){
const c=new Set(["2021-01-01","2021-01-18","2021-02-15","2021-04-02","2021-05-31","2021-07-05","2021-09-06","2021-11-25","2021-12-24"]);
const f=new Intl.DateTimeFormat("en-GB",{timeZone:"America/New_York",hour:"2-digit",hourCycle:"h23"});
const out={n:0,nominalUTC:{},strictFirstH1UTC:{},fixed20:{correct:0,early:0,late:0,earlyHours:0,lateHours:0},fixed21:{correct:0,early:0,late:0,earlyHours:0,lateHours:0},equalityExcludes:0,fixtures:{}};
for(let t=Date.parse("2021-01-01");t<=Date.parse("2021-12-31");t+=86400000){
 const d=new Date(t),k=d.toISOString().slice(0,10),wd=d.getUTCDay();if(wd===0||wd===6||c.has(k))continue;
 const local=k==="2021-11-26"?13:16;
 const dst=k>="2021-03-14"&&k<"2021-11-07";
 const utc=local+(dst?4:5),strict=utc+1;
 if(Number(f.format(new Date(t+utc*3600000)))!==local)throw Error("timezone");
 out.n++;out.equalityExcludes++;out.nominalUTC[utc]=(out.nominalUTC[utc]??0)+1;
 out.strictFirstH1UTC[strict]=(out.strictFirstH1UTC[strict]??0)+1;
 for(const n of [20,21]){
  const o=out["fixed"+n],e=n-utc;
  if(e<0){o.early++;o.earlyHours-=e;}else if(e>0){o.late++;o.lateHours+=e;}else o.correct++;
 }
 if(["2021-03-12","2021-03-15","2021-11-05","2021-11-08","2021-11-26"].includes(k))out.fixtures[k]={local,utc,strict};
}
return out;
}
console.log(JSON.stringify(experiment(), null, 2));
