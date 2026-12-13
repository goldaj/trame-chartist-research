function run(raw){
 const E=Object.entries(JSON.parse(raw)).map(([d,v])=>{
  const date=d.slice(0,4)+"-"+d.slice(4,6)+"-"+d.slice(6);
  const a=Date.parse(date+"T"+(v.qualifies_without_conflict?v.utc.slice(0,2):"19")+":00:00Z")+3600000;
  return {a,qualified:v.qualifies_without_conflict};
 }).sort((a,b)=>a.a-b.a);
 if(E.length!==40||E.filter(s=>s.qualified).length!==36)throw Error("events");
 const H=3600000;
 const age=(x)=>x<24?0:x<72?1:x<168?2:3;
 const out={hours:0,before:0,conflict:0,qualified_ages:[0,0,0,0],carry_ages:[0,0,0,0],longest_conflict_h:0};
 let j=-1,q=-1,run=0;
 for(let t=Date.UTC(2017,0,1);t<Date.UTC(2022,0,1);t+=H){
  while(j+1<E.length&&E[j+1].a<=t){j++;if(E[j].qualified)q=j;}
  out.hours++;
  if(q<0){out.before++;continue;}
  const k=age((t-E[q].a)/H);out.carry_ages[k]++;
  if(j===q){out.qualified_ages[k]++;run=0;}
  else{out.conflict++;run++;out.longest_conflict_h=Math.max(out.longest_conflict_h,run);}
 }
 if(out.before+out.conflict+out.qualified_ages.reduce((a,b)=>a+b,0)!==out.hours)throw Error("coverage");
 return out;
}
console.log(JSON.stringify(run(require("node:fs").readFileSync(process.argv[2],"utf8")),null,2));
