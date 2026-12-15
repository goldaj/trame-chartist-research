// Run with Node.js. Discrete fixture; not a model of publishing latency.
const E=[{k:"M"},...["A","P"].flatMap(k=>[-1,0,1].map(v=>({k,v})))], N=5;
const maps=[new Map(),new Map(),new Map()], fixture=[];
let paths=0,records=0,repeat=0,freshFlat=0,noFreshFlat=0;
function add(keys,k){
 for(let j=0;j<keys.length;j++){
  const m=maps[j];if(!m.has(keys[j]))m.set(keys[j],new Map());
  const z=m.get(keys[j]);z.set(k,(z.get(k)||0)+1);
 }
}
function replay(){
 let last={v:0,d:-1,k:"P"};
 for(let d=0;d<N;d++){
  const yesterday=last.v,ev=fixture[d];
  for(const phase of ["A","P"]){
   if(ev.k===phase)last={v:ev.v,d,k:phase};
   const fresh=last.d===d, truth=fresh?last.k:"carry", ageDays=d-last.d;
   const h=phase==="A"?0:1, src=last.k==="A"?0:1;
   const coarse=[phase,last.v,last.v-yesterday].join(":");
   add([coarse,[coarse,ageDays].join(":"),[coarse,2*ageDays+h-src,last.k].join(":")],truth);
   if(phase==="P"){
    records++;
    if(last.v===yesterday){
     repeat++;if(fresh)freshFlat++;else noFreshFlat++;
    }
   }
  }
 }
}
function walk(i){if(i===N){paths++;replay();return;}for(const ev of E){fixture[i]=ev;walk(i+1)}}
walk(0);
const names=["level_change","age_days","age_and_type"];
const ambiguity=Object.fromEntries(maps.map((m,i)=>{
 let keys=0,origins=0,minWrong=0;
 for(const z of m.values()){
  const counts=[...z.values()];if(counts.length<2)continue;
  keys++;origins+=counts.reduce((x,v)=>x+v,0);minWrong+=counts.reduce((x,v)=>x+v,0)-Math.max(...counts);
 }
 return [names[i],{keys:m.size,ambiguous_keys:keys,ambiguous_origins:origins,min_wrong:minWrong}];
}));
if(paths!==7**N||freshFlat+noFreshFlat!==repeat||ambiguity.age_and_type.ambiguous_origins!==0)throw Error('fixture invariant');
// Morning observation ignores the PM branch until it is published.
for(const v of [-1,0,1]) for(const ev of E.filter(e=>e.k!=="A")){
 const visible=(previous,e)=>e.k==="A"?e.v:previous;
 if(visible(v,ev)!==visible(v,E[0]))throw Error('lookahead');
}
console.log(JSON.stringify({paths,all_origins:2*records,closing_origins:records,repeat,freshFlat,noFreshFlat,ambiguity},null,2));
