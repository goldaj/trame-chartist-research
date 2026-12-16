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
const stats={total:ext.length,actualCut:ext.filter(x=>x.f>=0).length,noOhlc:0,noFirst:0,noSecond:0,narrow:{cert:0,right:0,correctCut:0,wrongDate:0,wrongAbsence:0},wide:{cert:0,right:0,correctCut:0,wrongDate:0,wrongAbsence:0},retracted:0,newlyCertified:0,trained:0};
function add(z,answer,g){
 if(answer===null)return;
 z.cert+=g.length;
 for(const a of g){
  if(a.f===answer){z.right++;if(answer>=0)z.correctCut++;}
  else if(answer<0)z.wrongAbsence++;else z.wrongDate++;
 }
}
for(const [o,g] of B){
 if(!A.has(o)){stats.noOhlc+=g.length;continue;}
 const rule=pick(A.get(o));stats.trained+=rule.gain;
 for(const [a,part] of group(g,r=>r.w[rule.k])){
  const secondRule=rule.branches.get(a);
  if(!secondRule){stats.noFirst+=part.length;continue;}
  for(const [b,h] of group(part,r=>r.w[secondRule.j])){
   const candidates=secondRule.leaves.get(b);
   if(!candidates){stats.noSecond+=h.length;continue;}
   const old=single(candidates), now=single(h);
   add(stats.narrow,old,h);add(stats.wide,now,h);
   if(old!==null&&now===null)stats.retracted+=h.length;
   if(old===null&&now!==null)stats.newlyCertified+=h.length;
  }
 }
}
if(stats.wide.wrongDate||stats.wide.wrongAbsence||stats.newlyCertified)throw Error("inclusion");
console.log(JSON.stringify(stats,null,2));
