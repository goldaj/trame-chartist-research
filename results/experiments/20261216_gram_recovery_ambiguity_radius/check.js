function first(w){
 let hi=0,lo=0,down=false;
 for(let j=1;j<w.length;j++){
  const x=w[j];
  if(!down){hi=Math.max(hi,x);if(hi-x>=2){lo=x;down=true;}}
  else {lo=Math.min(lo,x);if(x-lo>=2)return j;}
 }
 return -1;
}
const J=[1,2,3,4,5];
function corpus(radius){
 const n=2*radius+1,out=[];
 for(let i=0;i<n**6;i++){
  const w=[0];for(let j=0;j<6;j++)w.push(w.at(-1)+(Math.floor(i/n**j)%n)-radius);
  out.push({w,f:first(w),o:[Math.max(...w),Math.min(...w),w.at(-1)].join(":")});
 }
 return out;
}
function group(g,key){
 const m=new Map();for(const x of g){const k=key(x);if(!m.has(k))m.set(k,[]);m.get(k).push(x);}return m;
}
function single(g){if(!g)return null;return g.every(x=>x.f===g[0].f)?g[0].f:null;}
const train=corpus(1),ext=corpus(2);
const A=group(train,x=>x.o),B=group(ext,x=>x.o);
function second(g,k){
 const cand=J.filter(j=>k!==j).map(j=>{const leaves=group(g,x=>x.w[j]);let gain=0;
 for(const leaf of leaves.values())if(single(leaf)!==null)gain+=leaf.length;
 return {j,leaves,gain};});
 return cand.reduce((a,b)=>a.gain>=b.gain?a:b);
}
function pick(g){
 const cand=J.map(k=>{
 const branches=new Map();let gain=0;
 for(const [x,leaf] of group(g,r=>r.w[k])){const rule=second(leaf,k);gain+=rule.gain;branches.set(x,rule);}
 return {k,branches,gain};
 });return cand.reduce((a,b)=>a.gain>=b.gain?a:b);
}
function jumps(a){return a.w.slice(1).filter((x,i)=>Math.abs(x-a.w[i])===2).length;}
const range=[0,1,2,3,4,5,6];
const data=ext.map(a=>Object.assign(a,{j:jumps(a)}));
const rows=range.map(k=>({budget:k,admitted:data.filter(a=>a.j<=k).length,admitted_cut:data.filter(a=>a.j<=k&&a.f>=0).length,
 known:0,known_cut:0,global_claim:0,global_false:0,global_false_cut:0,global_false_absence:0}));
const margins={};
let sampleBoundary=0;
for(const [o,g] of B){
 if(!A.has(o))continue;
 const r=pick(A.get(o));
 for(const [a,part] of group(g,r0=>r0.w[r.k])){
  const secondRule=r.branches.get(a);
  if(!secondRule)continue;
  for(const [b,h] of group(part,r0=>r0.w[secondRule.j])){
   const candidates=secondRule.leaves.get(b),base=single(candidates);
   if(base===null)continue;
   sampleBoundary++;
   const conflict=h.filter(x=>x.f!==base),margin=conflict.length?Math.min(...conflict.map(x=>x.j)):Infinity;
   if(margin===0)throw Error("narrow contradiction");
   margins[String(margin)]=(margins[String(margin)]??0)+h.length;
   for(const z of rows){
    if(margin<=z.budget)continue;
    z.global_claim+=h.length;
    z.global_false+=conflict.length;
    if(base<0)z.global_false_absence+=conflict.length;else z.global_false_cut+=conflict.length;
    for(const x of h)if(x.j<=z.budget){
     if(x.f!==base)throw Error("certification violated on admissible");z.known++;if(base>=0)z.known_cut++;
    }
   }
  }
 }
}
if(rows[0].global_claim!==3780||rows[0].global_false!==802||rows[6].global_claim!==287)throw Error("previous report mismatch");
console.log(JSON.stringify({margins_by_paths:margins,narrow_certified_leaves:sampleBoundary,rows},null,2));
