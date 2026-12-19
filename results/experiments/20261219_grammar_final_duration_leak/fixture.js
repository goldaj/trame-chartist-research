// node fixture.js
const history=[0,0,1,1,1];
const maps={ongoing_age:new Map(),causal_closed_plus_age:new Map(),oracle_final_length:new Map()};
for(let i=0;i<32;i++){
 const path=[...history,...Array.from({length:5},(_,k)=>(i>>k)&1)], n=path.findIndex((x,k)=>k>=5&&x===0);
 const target=path[5];
 const feats={ongoing_age:3,causal_closed_plus_age:"0:2|1:3",
              oracle_final_length:n===-1?"censored_at_8":n-2};
 for(const [k,v] of Object.entries(feats)){
  if(!maps[k].has(v))maps[k].set(v,[0,0]);
  maps[k].get(v)[target]++;
 }
}
const result=Object.fromEntries(Object.entries(maps).map(([k,map])=>[k,{symbols:map.size,
 max_correct:[...map.values()].reduce((s,c)=>s+Math.max(...c),0)}]));
if(result.ongoing_age.symbols!==1||result.causal_closed_plus_age.symbols!==1||
 result.ongoing_age.max_correct!==16||result.causal_closed_plus_age.max_correct!==16||
 result.oracle_final_length.max_correct!==32)throw Error("leak witness");
console.log(JSON.stringify(result));