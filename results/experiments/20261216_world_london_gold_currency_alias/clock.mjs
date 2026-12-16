const mins=(zone,d)=>{
 const parts=new Intl.DateTimeFormat("en-GB",{timeZone:zone,hour:"2-digit",minute:"2-digit",hourCycle:"h23"}).formatToParts(new Date(d+"T12:00:00Z"));
 return 60*+parts.find(o=>o.type==="hour").value+(+parts.find(o=>o.type==="minute").value)-720;
};
function trial(){
 const out={};
 for(let ts=Date.UTC(2020,0,1);ts<Date.UTC(2022,0,1);ts+=86400000){
 const d=new Date(ts),day=d.getUTCDay();if(day===0||day===6)continue;
 const date=d.toISOString().slice(0,10),y=date.slice(0,4);
 const uk=995-mins("Europe/London",date),us=960-mins("America/New_York",date);
 const delta=us-uk;if(![205,265].includes(delta))throw Error(date+" "+delta);
 if(!out[y])out[y]={weekdays:0,lags_minutes:{205:0,265:0},atypical_weeks:{}};
 const r=out[y];r.weekdays++;r.lags_minutes[delta]++;
 if(delta===205){const k=date.slice(0,7);r.atypical_weeks[k]=(r.atypical_weeks[k]||0)+1;}
 }
 return out;
}
console.log(JSON.stringify(trial(),null,2));
