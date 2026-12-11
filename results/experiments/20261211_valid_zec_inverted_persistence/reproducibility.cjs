// Usage: node reproducibility.cjs metrics_2020.json metrics_2021.json
const fs=require('node:fs');
const out=process.argv.slice(2).map(p=>{
 const m=JSON.parse(fs.readFileSync(p,'utf8'));
 const {braid,ema50_200_d1,persistence_d1}=m.scores;
 return {period:Object.keys(braid.months).join(', '),n:m.n,
 candidate:braid.ba,ema:ema50_200_d1.ba,persistence:persistence_d1.ba,
 inverted_persistence:1-persistence_d1.ba,
 by_month:Object.entries(braid.months).filter(([_,x])=>x.ba!==null).map(([k,x])=>({
 month:k,n:x.n,above_half:x.ba>.5,beats_ema:x.ba>ema50_200_d1.months[k].ba,
 beats_persistence:x.ba>persistence_d1.months[k].ba,
 beats_inverted_persistence:x.ba>1-persistence_d1.months[k].ba}))};
});
console.log(JSON.stringify(out,null,2));
