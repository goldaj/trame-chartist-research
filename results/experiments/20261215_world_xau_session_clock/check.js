"use strict";
function check(X){
  const expected=["2021-01-10","2021-01-11","2021-01-12","2021-01-16","2021-08-15","2021-08-16","2021-08-17","2021-08-21"];
  const output={hours:0,inactive_assumed:0,active_assumed:0,flat_assumed_active:0,moves_assumed_inactive:0,by_day:{}};
  for(const d of expected){
    const t=Date.parse(d+"T19:00:00Z");
    const rows=X[d].trim().split(/\r?\n/).map(x=>x.split(",").map(Number));
    if(rows.length!==300||rows.some(([q,o,h,l,c],i)=>q!==t+60e3*i||c<=0||o<=0||l>Math.min(o,c)||h<Math.max(o,c)))throw Error(d);
    const v=[],summer=d.includes("-08-"),day=new Date(t).getUTCDay(),halt=summer?21:22;
    for(let i=0;i<5;i++){
      const hour=19+i, b=rows.slice(60*i,60*(i+1));
      const active=day===6?false:day===0?hour>halt:hour!==halt;
      const moves=Math.max(...b.map(r=>r[2]))>Math.min(...b.map(r=>r[3]));
      v.push({hour,active,moves});
      output.hours++;output[active?"active_assumed":"inactive_assumed"]++;
      if(active&&!moves)output.flat_assumed_active++;
      if(!active&&moves)output.moves_assumed_inactive++;
    }
    output.by_day[d]=v;
  }
  return output;
}

const fs=require("node:fs");console.log(JSON.stringify(check(JSON.parse(fs.readFileSync(process.argv[2],"utf8"))),null,2));
