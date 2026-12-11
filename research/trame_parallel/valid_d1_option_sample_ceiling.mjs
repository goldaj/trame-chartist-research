import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const day=86400000;
export function run(report){
 const dates=[];
 for(let y=2019;y<=2021;y++)for(let m=0;m<12;m++){
  const t=Date.UTC(y,m,1);
  if(t>=Date.UTC(2019,2,30)&&t<Date.UTC(2022,0,1))dates.push(t);
 }
 assert.equal(dates.length,33);
 const rare=Math.min(...report.solutions.flatMap(s=>[s.n0,s.n1]));
 const needed=Math.ceil((.60-report.base)*2*rare);
 const scenarios=[1,2,3].map(hold=>{
  const org=new Set(dates.flatMap(t=>Array.from({length:hold},(_,j)=>t+(j+1)*day)).filter(t=>t+day<Date.UTC(2022,0,1)));
  assert.equal(org.size,dates.length*hold);
  return {hold_days:hold,support:org.size,max_ba:report.base+org.size/(2*rare),min_more_rare_fixes:Math.max(0,needed-org.size)};
 });
 assert.ok(scenarios[0].max_ba<.60&&scenarios[1].max_ba<.60);
 return {full_n:report.n,monthly_renders:dates.length,rare_support:rare,needed,scenarios};
}
if(process.argv[2])console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],"utf8"))),null,2));
