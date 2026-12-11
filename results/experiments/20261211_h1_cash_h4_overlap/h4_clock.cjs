// node h4_clock.cjs; Nasdaq cash-session calendar fixtures only.
const assert=require("node:assert/strict");const HOUR=60;
const rows=[["2021-03-12",870,1260],["2021-03-15",810,1200],["2020-12-24",870,1080]];
const stats=rows.map(([day,o,c])=>{
 const h=[o,o+4*HOUR],fixed=[16*60,20*60];
 const ok=h[1]<=c&&fixed[0]>=o&&fixed[1]<=c;
 if(!ok)return {day,minutes:c-o,anchored_completes:h[1]<=c,fixed_completes:fixed[1]<=c&&fixed[0]>=o};
 const overlap=Math.min(h[1],fixed[1])-Math.max(h[0],fixed[0]);
 return {day,minutes:c-o,delay_from_open_min:fixed[0]-o,overlap_min:overlap,
 union_min:480-overlap,anchored_close_min:h[1],
 hourly_origins_anchored_only:Array.from({length:24},(_,i)=>i).filter(i=>60*i>h[1]&&60*i<=fixed[1])};
});
assert.equal(stats[0].overlap_min,150);assert.equal(stats[1].overlap_min,90);
assert.equal(stats[2].anchored_completes,false);assert.equal(stats[2].fixed_completes,false);
console.log(JSON.stringify(stats,null,2));
