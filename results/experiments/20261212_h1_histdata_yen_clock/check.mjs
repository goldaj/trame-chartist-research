const H=3600000, first=Date.UTC(2021,0,1), stop=Date.UTC(2022,0,1);
const tz=new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",timeZoneName:"shortOffset",hour:"numeric"});
function offset(u) {return Number(tz.formatToParts(new Date(u)).find(p=>p.type==="timeZoneName").value.replace("GMT",""));}
function must(x){if(!x)throw Error("fixture");}
const summer=Date.UTC(2021,6,6,11),winter=Date.UTC(2021,0,6,11);
function usable(actualClose, marginH){return actualClose+marginH*H;}
must(offset(summer)===-4 && offset(winter)===-5);
must(usable(summer-H,1)===summer && usable(summer,1)===summer+H);
let hours=0,shift=0,continuousIntervals=[];
for(let w=first,last=false;w<stop;w+=H){
  const u=w+5*H, different=offset(u)!==-5;
  hours++; shift+=Number(different);
  if(different&&!last)continuousIntervals.push({startNominalUTC:new Date(u).toISOString()});
  if(!different&&last)continuousIntervals.at(-1).endNominalUTCExclusive=new Date(u).toISOString();
  last=different;
}
const aggregate={hours,shift,ratio:shift/hours,continuousIntervals};

console.log(JSON.stringify(aggregate));
