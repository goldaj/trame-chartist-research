// node check.mjs
const E=[[0,1],[1,2],[2,0]];
function* full(c=[0,0,0],w=""){
 if(w.length===9){yield w;return;}
 for(let i=0;i<3;i++)if(c[i]<3){c[i]++;yield* full(c,w+i);c[i]--;}
}
function margin(w){
 const d=[0,0,0],c=[0,0,0];
 for(const ch of w)if(ch!=="?"){
  const x=+ch;
  for(const [k,[a,b]] of E.entries())d[k]+=(x===b?c[a]:0)-(x===a?c[b]:0);
  c[x]++;
 }
 return d;
}
function* completions(w){
 const i=w.indexOf("?");
 if(i<0){yield w;return;}
 for(let x=0;x<3;x++)yield* completions(w.slice(0,i)+x+w.slice(i+1));
}
const state=d=>d.every(x=>x>0)?1:d.every(x=>x<0)?-1:0;
const W=[...full()], out=[];
for(const holes of [1,2]){
 const partial=new Map();
 for(const w of W)for(let i=0;i<w.length;i++)
 for(let j=holes===1?i:i+1;j<(holes===1?i+1:w.length);j++){
  const path=w.split("").map((c,k)=>k===i||k===j?"?":c).join("");
  if(!partial.has(path))partial.set(path,new Set());partial.get(path).add(state(margin(w)));
 }
 const r={holes,partial:partial.size,exact_possible:0,exact_certified:0,marginal_possible:0,marginal_false_directions:0,marginal_false_patterns:0,deleted_cycles:0,deleted_not_certified:0,deleted_impossible:0,counterexample:null};
 for(const [w,known] of partial){
  const ds=[...completions(w)].map(margin), st=new Set(ds.map(state));
  if([...known].some(k=>!st.has(k)))throw Error("lost an admissible completion");
  const min=E.map((_,k)=>Math.min(...ds.map(v=>v[k]))),max=E.map((_,k)=>Math.max(...ds.map(v=>v[k])));
  const exact=[-1,1].filter(s=>st.has(s)),box=[...(min.every(x=>x<0)?[-1]:[]),...(max.every(x=>x>0)?[1]:[])];
  if(exact.some(k=>!box.includes(k)))throw Error("bad bound");
  const cert=st.size===1&&exact.length>0;
  if((max.every(x=>x<0)||min.every(x=>x>0))!==cert)throw Error("certainty mismatch");
  const falseDir=box.filter(k=>!exact.includes(k));
  r.exact_possible+=exact.length>0;r.marginal_possible+=box.length>0;r.exact_certified+=cert;
  r.marginal_false_directions+=falseDir.length;r.marginal_false_patterns+=falseDir.length>0;
  if(falseDir.length&&!r.counterexample)r.counterexample={w,min,max,exact,box,completions:[...completions(w)].map(u=>[u,margin(u)])};
  const removed=state(margin(w));
  if(removed){r.deleted_cycles++;r.deleted_not_certified+=!(cert&&st.has(removed));r.deleted_impossible+=!st.has(removed);}
 }
 out.push(r);
}
console.log(JSON.stringify(out,null,2));
