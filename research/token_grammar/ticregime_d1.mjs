import { readFileSync } from "node:fs";
const proto="967fca616aee415df2114415855a6e0a6e7e6a8a";
const refs=[
  {d:"2011-01-18",id:"tg1026",line5:50.6,line8:14.5,line10:11.1,line13:-1.3,line30:39.0},
  {d:"2016-01-19",id:"jl0324",line5:37.5,line8:-13.4,line10:.9,line13:-2.9,line30:-3.2},
  {d:"2021-01-19",id:"sm1240",line5:30.8,line8:60.2,line10:-21.2,line13:1.7,line30:214.1}
];
function audit(entries){
 const release=new Set(),obs=new Set(),months=new Set();
 const bins={TRAIN:0,MONITOR:0};
 for(const [d,o] of entries){
   if(!/^20(?:1[0-9]|2[01])-\d\d-\d\d$/.test(d)||!/^20\d\d-\d\d$/.test(o)||release.has(d)||obs.has(o)||o>=d.slice(0,7)||d>="2022-01-01")throw Error("Calendrier non qualifié");
   months.add(d.slice(0,7));release.add(d);obs.add(o);
   bins[d<"2017-01-01"?"TRAIN":"MONITOR"]++;
 }
 if(months.size!==144||bins.TRAIN!==84||bins.MONITOR!==60)throw Error("Mois attendus manquants");
 const samples=refs.map(x=>{const key=Object.fromEntries(entries)[x.d];if(!key)throw Error("Jalon sans date");
 const round=v=>Math.round(v*10)/10;
 return {...x,obs:key,net_treasuries_private_and_official:round(x.line5+x.line10),
 net_equities_private_and_official:round(x.line8+x.line13)};});
 return {protocol:proto,counts:bins,months:months.size,samples,btc_fit:false};
}
const d=JSON.parse(readFileSync(process.argv[2],"utf8"));
const a=audit(d),b=audit(d);
if(JSON.stringify(a)!==JSON.stringify(b)||a.samples[0].net_treasuries_private_and_official!==61.7||a.samples[2].net_treasuries_private_and_official!==9.6)throw Error("Contrôle invalide");
console.log(JSON.stringify(a,null,2));
