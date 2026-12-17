// Synthetic invariants for the causal leave-target-venue-out London fixing proxy.
// This is not the administrator's production index: it rejects missing bins,
// uses an explicit lower weighted-median tie rule, and expects UTC epoch ms,
// a prevalidated venue roster, and source receipt times from the caller.
// No market data or external dependency. Replay: node brr_proxy_fixture.mjs.

function proxy(trades,target,end,origin) {
  if(origin<end+3600000) return null;
  let bins=Array.from({length:12},()=>[]);
  for(let t of trades) {
    if(t.market===target||t.when<end-3600000||t.when>=end||t.seen>origin||!(t.size>0)||!(t.price>0))continue;
    bins[Math.floor((t.when-end+3600000)/300000)].push(t);
  }
  if(bins.some(b=>!b.length))return null;
  return bins.map(b=>{
    b.sort((a,b)=>a.price-b.price);
    let half=b.reduce((s,t)=>s+t.size,0)/2;
    for(let t of b){half-=t.size;if(half<=0)return t.price;}
  }).reduce((a,b)=>a+b,0)/12;
}
const end=36000000, origin=end+3600000;
const fixture=Array.from({length:12},(_,i)=>({market:"B",when:end-3600000+300000*i,seen:origin-1,price:100+i,size:1}));
if(proxy(fixture,"A",end,origin)!==105.5)throw Error("equal-bin weighting");
if(proxy([{market:"A",when:fixture[0].when,seen:origin,price:1,size:10000},...fixture],"A",end,origin)!==105.5)throw Error("target contributes");
if(proxy(fixture,"A",end,origin-1)!==null)throw Error("before eligible origin");
if(proxy([...fixture.slice(1),{...fixture[0],seen:origin+1}],"A",end,origin)!==null)throw Error("late tape joined");
if(proxy([...fixture.slice(1),{...fixture[0],when:end}],"A",end,origin)!==null)throw Error("right boundary joined");

console.log("5 synthetic invariants validated");
