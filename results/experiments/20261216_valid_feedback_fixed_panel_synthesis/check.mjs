// node check.mjs h1_resolution.json j1_volume.json h1_router.json j1_router.json
function combine(hr, dv, hh, dh){
 const rows=[];
 const add=(m,year,a,b,base)=>rows.push({m,year,vs_delay_ba:a.ba-b.ba,vs_delay_brier:b.brier-a.brier,vs_base_ba:a.ba-base.ba,vs_base_brier:base.brier-a.brier});
 for(const year of ['2020','2021']){
  for(const [k,v] of Object.entries(hr.years[year].families))add('H1 '+k,year,v.scores.online,v.scores.delay7,hr.years[year].cut);
  const a=dv.years[year].scores,b=hh.years[year].scores,c=dh[year].scores;
  add('J1 volume',year,a.volume_recent,a.volume_retarde,a.twin);
  add('H1 routeur',year,b.online,b.delay7,b.cut);
  add('J1 routeur',year,c.online,c.delayed,c.twin);
 }
 const fields=['vs_delay_ba','vs_delay_brier','vs_base_ba','vs_base_brier'];
 const positives=Object.fromEntries(fields.map(k=>[k,rows.filter(r=>r[k]>0).length]));
 const repeated=Object.fromEntries(fields.map(k=>[k,[...new Set(rows.map(r=>r.m))].filter(m=>rows.filter(r=>r.m===m&&r[k]>0).length===2)]));
 return {rows,positives,repeated};
}
import {readFileSync} from "node:fs";
console.log(JSON.stringify(combine(...process.argv.slice(2).map(p=>JSON.parse(readFileSync(p,'utf8')))),null,2));
