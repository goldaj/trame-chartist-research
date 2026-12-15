const specs=[
 ["2020-10-23", "ancien horaire",915,915],
 ["2020-10-26", "nouvel horaire",900,915],
 ["2020-11-02", "nouvel horaire",900,915],
 ["2020-11-27", "séance écourtée",720,735],
 ["2021-01-25", "VWAP introduit",900,915],
];
const fmt=new Intl.DateTimeFormat("en-US",{timeZone:"America/Chicago",hourCycle:"h23",hour:"2-digit",minute:"2-digit"});
const iso=(d,c)=>{
 const noon=Date.parse(d+"T12:00:00Z");
 const [h,m]=fmt.formatToParts(noon).filter(p=>["hour","minute"].includes(p.type)).map(p=>Number(p.value));
 const localDelta=h*60+m-720;
 const x=Date.parse(d+"T00:00:00Z")+(c-localDelta)*60000;
 return new Date(x).toISOString().slice(11,16);
};
function run(){return specs.map(([date,event,ref,end])=>({date,event,refUTC:iso(date,ref),endUTC:iso(date,end)}))}

console.log(JSON.stringify(run(),null,2));
