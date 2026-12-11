// node split_clock.cjs; fixtures only, not market prices.
const assert=require("node:assert/strict");
const split=4;
const open=Date.parse("2021-07-20T13:30:00Z");
const before=Date.parse("2021-07-19T20:00:00Z");
const after=Date.parse("2021-07-20T20:00:00Z");
function stockRatio(a,b,format){
 if(!["raw","split_adjusted"].includes(format)) return null;
 const multiplier=format==="raw"&&a.t<open&&b.t>=open?split:1;
 return b.p*multiplier/a.p;
}
function asof(a,b,format,t){
 return b.t<t?stockRatio(a,b,format):null;
}
const a={t:before,p:400},b={t:after,p:102},adj={...a,p:a.p/split};
assert.equal(asof(a,b,"raw",after),null);
assert.equal(asof(a,b,"raw",after+3600_000),1.02);
assert.equal(asof(adj,b,"split_adjusted",after+3600_000),1.02);
assert.equal(asof(a,b,"unknown",after+3600_000),null);
let n=0;
for(let t=Date.parse("2021-07-20T00:00:00Z");t<=after;t+=3600_000){
 if(t>=open&&asof(a,b,"raw",t)===null)n++;
}
assert.equal(n,7);
console.log(JSON.stringify({correctReturn:stockRatio(a,b,"raw")-1,missedSplit:b.p/a.p-1,twice:b.p*split/adj.p-1,earlyHourlyOrigins:n},null,2));
