// Node.js, using IANA zones. Nominal grid only, not auction receipts.
const fmt=tz=>new Intl.DateTimeFormat("en",{timeZone:tz,hour:"2-digit",hourCycle:"h23"});
const lon=fmt("Europe/London"),ny=fmt("America/New_York");
const D=86400000, out={ny1000:0,ny1100:0,spring:[],autumn:[]};
for(let d=Date.UTC(2021,0,1);d<Date.UTC(2022,0,1);d+=D){
 if([0,6].includes(new Date(d).getUTCDay()))continue;
 const pm=d+(lon.format(d+14*3600000)==="15"?14:15)*3600000;
 const h=ny.format(pm);
 if(h==="10")out.ny1000++;
 else if(h==="11"){
  out.ny1100++; const date=new Date(d).toISOString().slice(0,10);
  (date.includes("-03-")?out.spring:out.autumn).push(date);
 } else throw Error(h);
}
if(out.ny1100!==15)throw Error('nominal grid');
console.log(JSON.stringify(out,null,2));
