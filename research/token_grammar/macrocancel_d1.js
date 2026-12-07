/* Rounded public GDPNow component fixture, no market data. */
function diff(before,after,quarterA,quarterB) {
  if (quarterA!==quarterB) return {rollover:true};
  if(before.length!==after.length) throw Error("Length mismatch");
  const d=after.map((x,i)=>x-before[i]);
  if(!d.every(Number.isInteger))throw Error("Noninteger input");
  const net=d.reduce((a,b)=>a+b,0);
  const gross=d.reduce((a,b)=>a+Math.abs(b),0);
  const lower=d.reduce((a,b)=>a+Math.max(0,Math.abs(b)-1),0);
  return {net,gross,cancellation:gross?1-Math.abs(net)/gross:null,
          grossLowerAtDisplayPrecision:lower,grossUpperAtDisplayPrecision:gross+d.length,
          netInterval:[net-d.length,net+d.length]};
}
function gate(day){
  const n=Date.parse(day+"T05:00:00Z");
  return n+86400000;
}
function asOf(o,rows){
  let x=null;
  for(const [d,z] of rows)if(o>=gate(d)) x=z;
  return x;
}
function run(){
  const p=[49,-72,49,-9,-31,39,-126,235],q=[77,-70,49,-9,-30,39,-157,235];
  const d=diff(p,q,3,3);
  const preview=Date.parse("2021-10-06T04:59:59Z");
  const fresh=Date.parse("2021-10-06T05:00:00Z");
  const sample=[["2021-10-04",p],["2021-10-05",q]];
  const assert=x=>{if(!x)throw Error("Fixture failed");};
  assert(d.net===0&&d.gross===62&&d.cancellation===1);
  assert(d.grossLowerAtDisplayPrecision===58&&d.grossUpperAtDisplayPrecision===70);
  assert(diff(p,p,3,3).cancellation===null&&diff(p,q,3,4).rollover);
  assert(diff([1,1],[2,2],3,3).cancellation===0);
  assert(asOf(preview,sample)===p&&asOf(fresh,sample)===q);
  assert(asOf(preview,[sample[0],["2021-10-05",[-999]]])===p);
  return {protocol:"511ca1b29203eeb57ba7fe856ba682ff71b4b150",btc_fit:false,displayedHeadlineDelta:0,
          candidateCrossesGrossHalfPoint:d.grossLowerAtDisplayPrecision>=50,
          firstEligibleD1:"2021-10-07T00:00:00.000Z",
          dateOnlyGate:new Date(fresh).toISOString(),fixtureAssertions:6,componentDiff:d};
}

console.log(JSON.stringify(run(), null, 2));
