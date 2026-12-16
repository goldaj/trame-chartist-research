function run(){
const assert=(q)=>{if(!q)throw Error("failed check");};
const modes=["event","anonymous","fixed"];
function token(xs,mode,limit=99){
 const active=new Map(),out=[];
 for(const a of xs){
  if(a.receipt>limit)break;
  const tick=a.receipt;
  for(const [k,v] of active)if(tick-v.receipt>2||(mode==="fixed"&&Math.floor(v.receipt/3)!==Math.floor(tick/3)))active.delete(k);
  const own=mode==="anonymous"?a.id:a.source;
  active.set(own,a);
  const other=[...active].find(([k,b])=>k!==own&&b.sign===a.sign);
  if(other){out.push({tick,sign:a.sign,ids:[other[1].id,a.id]});active.delete(own);active.delete(other[0]);}
 }
 return out;
}
function truth(xs,limit){
 for(let j=0;j<xs.length;j++){
  const a=xs[j];if(a.receipt>limit)break;
  for(let i=0;i<j;i++){
   const b=xs[i];
   if(b.source===a.source||b.sign!==a.sign||a.receipt-b.receipt>2)continue;
   if(xs.slice(i+1,j).some(x=>x.source===b.source))continue;
   return a.receipt;
  }
 }return null;
}
const stats={traces:0,prefix_checks:0,expected_quorum:0,modes:Object.fromEntries(modes.map(m=>[m,{fp:0,fn:0,late:0,early:0}])),lookahead_false_prefixes:0,lookahead_earlier_traces:0,consumption_checks:0};
for(let n=0;n<6**6;n++){
 const xs=Array.from({length:6},(_,i)=>{const a=Math.floor(n/(6**i))%6;return {id:i,receipt:i,sign:a%2,source:Math.floor(a/2)};});
 const y=truth(xs,99);
 stats.traces++;stats.expected_quorum+=Number(y!==null);
 for(const m of modes){
  const ts=token(xs,m), first=ts[0]?.tick??null;
  const z=stats.modes[m];
  z.fp+=Number(first!==null&&y===null);
  z.fn+=Number(first===null&&y!==null);
  if(first!==null&&y!==null){z.late+=Number(first>y);z.early+=Number(first<y);}
  if(m==="event"){
   assert(first===y);
   const ids=ts.flatMap(x=>x.ids);assert(ids.length===new Set(ids).size);
   stats.consumption_checks++;
   for(let i=0;i<6;i++){
    const alt=xs.map(a=>a.receipt<=i?a:{...a,source:(a.source+1)%3,sign:1-a.sign});
    assert(JSON.stringify(token(alt,m,i))===JSON.stringify(ts.filter(t=>t.tick<=i)));
    stats.prefix_checks++;
   }
  }
 }
 const delayed=[...xs.slice(1),{...xs[0],receipt:6}];
 assert((token(delayed,"event")[0]?.tick??null)===truth(delayed,99));
 const actual=truth(delayed,99);
 if(y!==null&&(actual===null||actual>y))stats.lookahead_earlier_traces++;
 for(let i=0;i<6;i++)if(y!==null&&y<=i&&(actual===null||actual>i))stats.lookahead_false_prefixes++;
}
return stats;
}
console.log(JSON.stringify(run(),null,2));
