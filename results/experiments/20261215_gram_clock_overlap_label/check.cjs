const assert = require("node:assert/strict");
const E=[-2,-1,0,1,2], rules={independent:(l,r)=>true,repeated:(l,r)=>r===l,opposed:(l,r)=>r===-l};
const out={};
for(const [mode,ok] of Object.entries(rules)){
 const z={n:0,upL:0,upR:0,disagree:0,nozero:0,disagree_nozero:0,dominance:0,dominance_break:0,disagree_at_zero:0,by_core:Array.from({length:3},()=>({n:0,d:0}))};
 for(const c of E)for(const l of E)for(const r of E){
  if(!ok(l,r))continue;
  const a=c+l,b=c+r,d=(a>0)!==(b>0),nozero=a!==0&&b!==0,s=Math.abs(c)>Math.max(Math.abs(l),Math.abs(r));
  const class0=Math.abs(c);
  z.n++;z.upL+=Number(a>0);z.upR+=Number(b>0);z.disagree+=Number(d);
  z.nozero+=Number(nozero);z.disagree_nozero+=Number(d&&nozero);z.disagree_at_zero+=Number(d&&!nozero);
  z.dominance+=Number(s);z.dominance_break+=Number(s&&d);
  z.by_core[class0].n++;z.by_core[class0].d+=Number(d);
 }
 assert.equal(z.dominance_break,0);
 assert.equal(5*z.upL,2*z.n);
 assert.equal(z.upL,z.upR);
 out[mode]=z;
}
assert.equal(out.repeated.disagree,0);
assert.equal(out.opposed.disagree_nozero+out.opposed.disagree_at_zero,out.opposed.disagree);
console.log(JSON.stringify(out,null,2));
