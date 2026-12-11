/* node research/trame_parallel/gram_periodic_landing_collision.js : fixtures only */
const W=8;
function front(w,verify=false){
 const all=[];let prior=false,stock=0,checks=0;
 for(let j=0;j<w.length;j++){
  const n=j+1;all.push(j+w[j]);stock+=w[j];
  if(n<3)continue;
  const open=new Set(all).size===n;
  const cyc=new Set(all.map(x=>x%n)).size===n;
  if(verify){
   const three=all.flatMap(x=>[x,x+n,x+2*n]);
   if(cyc!==(new Set(three).size===3*n)||cyc&&!open||cyc&&stock%n)throw Error("phase alias");
   checks++;
  }
  if(prior&&open&&stock%n===0&&!cyc)return {n,checks,arrivals:all.slice(),stock:stock/n};
  prior||=cyc;
 }
 return {n:0,checks};
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0,checks=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>1+((id>>2*i)&3)),q=front(w,true);
  counts[q.n]++;rev+=+(q.n!==front(w.slice().reverse()).n);checks+=q.checks;
  const key=w.slice().sort((x,y)=>x-y).join("");
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q.n>0)]??={w:w.join(""),q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,checks,words:4**W,counts,rev,witness};
}

function extra(){
 const fields={}, relation=new Set();
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>1+((id>>2*i)&3)), q=front(w);
   if(!q.n)continue;
   const a=q.arrivals, n=q.n, r=a.map(x=>x%n), d=n-new Set(r).size,c=a.filter(x=>x>=n).length;
   if(d<2 || d>3 || c<d || c>4)throw Error('bad bound');
   const m=Array.from({length:n},(_,i)=>i).filter(i=>!r.includes(i));
   const dup=[...new Set(r.filter((x,i)=>r.indexOf(x)!==i))];
   if(dup.reduce((x,y)=>x+y,0)-m.reduce((x,y)=>x+y,0)!==(q.stock-c)*n)throw Error('moment');
   const key=[d,q.stock,c].join(',');
   fields[key]=(fields[key]??0)+1;
   relation.add([n,d,q.stock,c].join(','));
 }
 return {fields,combos:relation.size};
}
const result=extra(); if(Object.keys(result.fields).some(k=>!k.startsWith('2,'))||result.combos!==13)throw Error('fixture');
if(typeof console!=='undefined')console.log(JSON.stringify(result));