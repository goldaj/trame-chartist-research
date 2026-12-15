const assert = require("node:assert/strict");
const E=[-1,0,1], sum=w=>w.reduce((a,b)=>a+b,0), q=w=>sum(w.slice(-2))-sum(w.slice(0,2));
const r={n:0,volume:{nonzero:0,sign_reverse:0,neutralized:0,certified:0,neutral_becomes_nonzero:0},
  bag:{nonzero:0,sign_reverse:0,neutralized:0,certified:0,neutral_becomes_nonzero:0},
  difference_certification:0,example:null};
function visit(w){
 if(w.length<6){for(const x of E)visit([...w,x]);return;}
 const all=w.map((_,i)=>w.filter((x,j)=>i!==j));
 const spec=q(w),bag=sum(w), f=all.map(q);
 const a=[spec+w[0]-w[2],spec+w[1]-w[2],spec,spec,spec-w[4]+w[3],spec-w[5]+w[3]];
 assert.ok(a.every((x,j)=>x===f[j]));
 const g=(v,x,o)=>{
  let cls=false;
  if(v!==0){
    o.nonzero++;
    o.sign_reverse+=Number(x.some(y=>v*y<0));
    o.neutralized+=Number(x.includes(0));
    cls=x.every(y=>v*y>0);
    o.certified+=Number(cls);
  } else o.neutral_becomes_nonzero+=Number(x.some(y=>y!==0));
  return cls;
 };
 const c=g(spec,f,r.volume),d=g(bag,all.map(sum),r.bag);
 r.difference_certification+=Number(c!==d);
 if(!r.example&&spec!==0&&f.some(x=>x*spec<0)&&d)r.example={w,spec,bag,allVolumeContrasts:f};
 r.n++;
}
visit([]);
assert.equal(r.n,729);
console.log(JSON.stringify(r,null,2));
