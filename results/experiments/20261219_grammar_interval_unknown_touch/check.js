const options=[[0],[0],[1],[2],[1,2],[0,1,2]];
const a=(p)=>{if(!p)throw Error('invariant')};
function prop(x) {
 let s=0; let none=true;
 for(let i=0;i<x.length&&none;i++) {
  for(const z of options[x[i]]) if(z) s|=1<<z;
  none=options[x[i]].includes(0);
 }
 return s|(none?1:0);
}
function enumerate(x,i=0,first=0) {
 if(i===x.length)return 1<<first;
 let s=0;
 for(const z of options[x[i]])s|=enumerate(x,i+1,first||z);
 return s;
}
function main() {
 const out={total:0,unique:0,ambiguous:0,forced_heuristic_unjustified:0,late_gap_tests:0,without_gap:0,without_gap_ambiguous:0};
 for(let k=0;k<6**5;k++) {
  const x=Array.from({length:5},(_,i)=>Math.floor(k/6**i)%6);
  const s=prop(x);
  a(s===enumerate(x));
  const shortcut=x.map(z=>z===2||z===4?1:z===3?2:0).find(z=>z)||0;
  a(s&1<<shortcut);
  const ambiguous=(s&(s-1))!==0;
  out.total++;
  out.ambiguous+=ambiguous;
  out.unique+=!ambiguous;
  out.forced_heuristic_unjustified+=ambiguous;
  if(!x.includes(5)){out.without_gap++;out.without_gap_ambiguous+=ambiguous;}
  const j=x.findIndex(z=>z>=2);
  if(j>=0&&(x[j]===2||x[j]===3)){
   for(let i=j+1;i<x.length;i++){
    const y=x.slice();y[i]=5;a(prop(y)===s);out.late_gap_tests++;
   }
  }
 }
 return JSON.stringify(out);
}
const got=main();a(got===main());console.log(got);
