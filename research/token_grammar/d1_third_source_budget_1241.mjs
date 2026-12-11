import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
export function run(input) {
  function one(fraction, harm, source) {
    const {n0,n1,cfe_class,venue_class}=source;
    const den=BigInt(2*n0*n1);
    const base=BigInt(Math.round(input.base*Number(den)));
    assert.ok(Math.abs(Number(base)/Number(den)-input.base)<1e-14);
    const [rare,common]=[n0,n1].sort((a,b)=>a-b);
    const wr=BigInt(common), wc=BigInt(rare);
    const cap=cfe_class.map((n,i)=>n+venue_class[i]);
    const old=Math.floor(input.total_covered_repairs*fraction/100);
    const oldRare=Math.min(old,cap[n0<n1?0:1]);
    const optim=BigInt(oldRare)*wr + BigInt(old-oldRare)*wc;
    const deficit=3n*den-5n*(base+optim-BigInt(harm)*wr);
    const need=(w)=>deficit<=0n?0:Number((deficit+5n*w-1n)/(5n*w));
    return {n0,n1,old,oldRare,rare:need(wr),common:need(wc)};
  }
  const scenarios=[0,25,50,75,100].flatMap(fraction=>[0,10].map(harm=>({fraction,harm,cases:input.solutions.map(s=>one(fraction,harm,s))})));
  for(const s of scenarios) for(const r of s.cases) assert.ok(r.rare<=r.common);
  for(const h of [0,10]) {
    const chain=scenarios.filter(x=>x.harm===h);
    for(let i=1;i<chain.length;i++) chain[i].cases.forEach((v,j)=>assert.ok(v.rare<=chain[i-1].cases[j].rare && v.common<=chain[i-1].cases[j].common));
  }
  assert.deepEqual(scenarios.find(s=>s.fraction===100&&s.harm===0).cases.map(x=>x.rare),input.solutions.map(x=>x.additional_best_case_repairs));
  return {scenarios,no_case_labels:true};
}
if(process.argv[2]) console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],"utf8"))),null,2));
