const alph=["base","extrema","middle","first"];
const slices=["all","closeUp","closeNonUp"];
const M=Object.fromEntries(slices.map(s=>[s,Object.fromEntries(alph.map(a=>[a,new Map()]))]));
function cut(w){
 let top=w[0],bottom=w[0],fell=false;
 for(let j=1;j<w.length;j++){
  const p=w[j];
  if(!fell){top=Math.max(top,p); if(top-p>=2){fell=true;bottom=p;}}
  else {bottom=Math.min(bottom,p);if(p-bottom>=2)return j;}
 }
 return -1;
}
const n=6;
for(let i=0;i<5**n;i++){
 const w=[0];for(let j=0;j<n;j++)w.push(w.at(-1)+Math.floor(i/5**j)%5-2);
 const L=Math.min(...w),H=Math.max(...w),C=w.at(-1),d=cut(w),k=[L,H,C].join(",");
 const b=[null, +(w.indexOf(L)<w.indexOf(H)), +(w[3]>0), +(w[1]>0)];
 for(const s of ["all",C>0?"closeUp":"closeNonUp"]) for(let j=0;j<alph.length;j++){
  const m=M[s][alph[j]],key=j?k+","+b[j]:k;
  if(!m.has(key))m.set(key,{n:0,poss:new Set()});
  const v=m.get(key);v.n++;v.poss.add(d);
 }
}
function summarize(m){
 const r={paths:0,groups:m.size,absent:0,exists_dated:0,exists_undated:0,existence_unknown:0};
 for(const {n,poss:p} of m.values()){
  r.paths+=n;
  const k=p.has(-1)?p.size===1?"absent":"existence_unknown":p.size===1?"exists_dated":"exists_undated";
  r[k]+=n;
 }
 return r;
}
const out=Object.fromEntries(slices.map(s=>[s,Object.fromEntries(alph.map(a=>[a,summarize(M[s][a])]))]));
for(const a of alph){
 const x=out.all[a],u=out.closeUp[a],d=out.closeNonUp[a];
 for(const k of Object.keys(x))if(x[k]!==u[k]+d[k])throw Error("close classes must partition aggregate");
 if(x.exists_dated<out.all.base.exists_dated || x.existence_unknown>out.all.base.existence_unknown)throw Error("additional bit cannot enlarge ambiguity");
}
console.log(JSON.stringify(out,null,2));
