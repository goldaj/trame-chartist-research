const q=[0,1,2,3,4],m=[5,7,10,20,30];
function features(x){
  const [a,b,c,d,e]=x, span=e-a;
  const u=2*(5*b-3*a-2*c),v=5*(2*d-c-e);
  return {gross:[Math.sign(c-a),Math.sign(e-c)],adj:x.slice(1).map((z,i)=>Math.sign(z-x[i])),
          u,v,scale:10*span,naive7:Math.sign(2*b-a-c)};
}
const stats={curves:0,flat:0,naiveDifferent:0,vanishingSum:0};const cells=new Map(),pooled=new Map();let witness,sumWitness;
for(const a of q)for(const b of q)for(const c of q)for(const d of q)for(const e of q){
  if(!(a<=b&&b<=c&&c<=d&&d<=e))continue;
  const p=[a,b,c,d,e],f=features(p),z=features(p.map(x=>7*x+11));
  stats.curves++;stats.flat+=+(f.scale===0);
  if(z.u*f.scale!==f.u*z.scale||z.v*f.scale!==f.v*z.scale)throw Error('not invariant');
  stats.naiveDifferent+=+(f.naive7!==Math.sign(f.u));
  stats.vanishingSum+=+(f.u+f.v===0&&f.u!==0);
  const k=[a,c,e].join(),entry=cells.get(k)??{signs:new Set(),curve:p};
  entry.signs.add([Math.sign(f.u),Math.sign(f.v)].join());
  if(!witness&&entry.signs.size>1)witness={m,curveA:entry.curve,curveB:p,commonPivot:[a,c,e]};
  cells.set(k,entry);
  const sumKey=k+':'+String(f.u+f.v);
  const cluster=pooled.get(sumKey)??{n:0,forms:new Set(),curve:p};
  cluster.n++;cluster.forms.add([f.u,f.v].join());
  if(!sumWitness&&cluster.forms.size>1)sumWitness={curveA:cluster.curve,curveB:p,pivot:[a,c,e],sum:f.u+f.v};
  pooled.set(sumKey,cluster);
}
const compared=[...cells.values()];
console.log(JSON.stringify({stats,sharedAnchors:compared.length,multipleForms:compared.filter(x=>x.signs.size>1).length,mergedShapes:[...pooled.values()].filter(x=>x.forms.size>1).length,witness,sumWitness},null,2));