// node pause_bridge_ohlc.cjs; exhaustive fixture, no market files.
const assert=require("node:assert/strict");const stats={paths:0,contradictions:0,missed_by_close:0,ohlc_groups_ambiguous_time:0,contradiction_ohlc_groups:0};
const seen=new Map();
for(const g of [-1,1]) for(let i=0;i<3**6;i++){
 let n=i,p=0,x=[0];for(let j=0;j<6;j++){p+=n%3-1;n=Math.floor(n/3);x.push(p)}
 const h=Math.max(...x),l=Math.min(...x),close=x.at(-1),first=x.findIndex(a=>g*a<0);
 const exists=g>0?l<0:h>0;assert.equal(exists,first>=0);stats.paths++;
 if(!exists)continue;
 stats.contradictions++;
 if(g*close>=0)stats.missed_by_close++;
 const key=JSON.stringify([g,h,l,close]);if(!seen.has(key))seen.set(key,new Set());
 seen.get(key).add(first);
}
stats.contradiction_ohlc_groups=seen.size;
stats.ohlc_groups_ambiguous_time=[...seen.values()].filter(x=>x.size>1).length;
console.log(JSON.stringify(stats,null,2));
