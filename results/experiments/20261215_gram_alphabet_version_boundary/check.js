// Run with Node.js. The fixture uses no market data.
const V=[-3,-2,-1,1,2,3], abs=Math.abs;
const sorted=a=>a.map(abs).sort((a,b)=>a-b);
const med=a=>sorted(a)[1];
const token=(u,q)=>2*Number(u>0)+Number(abs(u)>q);
const stats={paths:0,targets:0,transitions:0,gliding_vs_fixed:0,invalid_future_relabels:0,
 reencoded_prev:0,transition_status_change:0,identical_adjacent:0,identical_changed_contract:0};
let path=Array(7);
function visit(i){
 if(i<7){for(const x of V){path[i]=x;visit(i+1)}return;}
 stats.paths++;
 for(let i=3;i<7;i++){
  const q=med(path.slice(i-3,i)), x=path[i];
  const y=token(x,q);
  stats.targets++;
  stats.gliding_vs_fixed+=Number(y!==token(x,2));
  stats.invalid_future_relabels+=Number(y!==token(x,med(path.slice(i-2,i+1))));
  const twin=path.slice();
  twin[i]=x===3?-1:3;
  if(q!==med(twin.slice(i-3,i)))throw Error('threshold observes target');
  if(i===3)continue;
  const prev=path[i-1],prevq=med(path.slice(i-4,i-1));
  const truePrev=token(prev,prevq),renamedPrev=token(prev,q);
  stats.transitions++;
  stats.reencoded_prev+=Number(truePrev!==renamedPrev);
  stats.transition_status_change+=Number((truePrev!==y)!==(renamedPrev!==y));
  if(prev===x){
   stats.identical_adjacent++;
   stats.identical_changed_contract+=Number(y!==truePrev);
   if(y!==renamedPrev)throw Error('not the same alphabet');
  }
 }
}
visit(0);
if(stats.paths!==6**7||stats.targets!==4*6**7)throw Error('incomplete');
console.log(JSON.stringify(stats,null,2));
