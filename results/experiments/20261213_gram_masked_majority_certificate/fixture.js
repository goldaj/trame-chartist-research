console.log(JSON.stringify((()=>{
const labels=["ABC","ACB","BAC","BCA","CAB","CBA"];
const edges=["AB","BC","CA"];
const signs=labels.map(p=>edges.map(([a,b])=>p.indexOf(a)<p.indexOf(b)?1:-1));
const rows=[...signs,...edges.flatMap((_,i)=>[-1,1].map(s=>edges.map((_,j)=>i===j?s:0)))];
const ext=rows.map(r=>signs.filter(x=>x.every((v,i)=>!r[i]||r[i]===v)));
const cycle=v=>v.every(x=>x>0)?1:v.every(x=>x<0)?-1:0;
const result={};let falsePossibleWitness,robustMaskedWitness;
for(let n of [3,5]){
 const s={total:0,masked:0,drop_cycles:0,drop_unsupported:0,robust:0,robust_masked:0,forbidden:0,ambiguous:0,marginal_false_possible:0,marginal_certification_mismatch:0};
 function visit(w,j){
  if(w.length<n){for(let i=j;i<rows.length;i++)visit([...w,i],i);return}
  s.total++;
  const r=w.map(i=>rows[i]),isMasked=w.some(i=>i>=6);
  s.masked+=+isMasked;
  const mar=edges.map((_,j)=>r.reduce((a,b)=>a+b[j],0));
  const unknown=edges.map((_,j)=>r.filter(a=>a[j]===0).length);
  const knownPossible=[-1,1].some(v=>mar.every((x,j)=>v*x+unknown[j]>0));
  const knownCertain=cycle(mar.map((x,j)=>Math.sign(x)*Math.max(0,Math.abs(x)-unknown[j])));
  const outcomes=new Set();
  function extend(k,a){if(k===n){outcomes.add(cycle(a));return}
    for(const z of ext[w[k]])extend(k+1,a.map((x,j)=>x+z[j]));
  }
  extend(0,[0,0,0]);
  const exact=outcomes.size===1?[...outcomes][0]:null;
  if(exact){s.robust++;if(isMasked){s.robust_masked++;robustMaskedWitness??={n,w:r,exact}}}
  else if(exact===0)s.forbidden++;
  else s.ambiguous++;
  const dropped=cycle(mar);
  if(dropped){s.drop_cycles++;if(exact!==dropped)s.drop_unsupported++}
  if(exact===0&&knownPossible){s.marginal_false_possible++;falsePossibleWitness??={n,w:r}}
  s.marginal_certification_mismatch+=+(knownCertain!==(exact??0));
  if(!isMasked&&exact!==cycle(mar))throw Error("complete input mismatch");
  if(knownCertain&&knownCertain!==exact)throw Error("false certainty");
 }
 visit([],0);
 result[n]=s;
}
return {result,falsePossibleWitness,robustMaskedWitness};
})(),null,2));
