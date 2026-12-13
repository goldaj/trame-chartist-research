// node fixture.cjs (no dependencies)
const assert=require("node:assert/strict");
const topology=(a,b)=>{
 let cross=0,nest=0;
 for(const [x,y] of a)for(const [u,v] of b){
  cross+=+(x<u&&u<y&&y<v||u<x&&x<v&&v<y);
  nest+=+(x<u&&v<y||u<x&&y<v);
 }
 return [cross,nest].join(",");
};
function close(w){
 let v=[0,0],seen=0;
 for(let i=0;i<w.length;i++){
  const a=w[i]>>1;seen|=1<<a;v[a]+=(w[i]&1)?-1:1;
  if(seen===3&&v.every(x=>x===0))return i+1;
 }
 return 0;
}
function replay(w,fifo){
 const q=[[],[]],C=[[],[]],answers=new Set();let witness,paths=0;
 function go(i){
  if(i===w.length){
   assert(q.every(x=>!x.length));
   answers.add(topology(...C));paths++;
   if(fifo)witness=C.map(ar=>ar.map(([x,y,s])=>[y-x,s]).sort());
   return;
  }
  const a=w[i]>>1,s=w[i]&1,r=q[a],c=C[a];
  if(!r.length||r[0][1]===s){
   r.push([i,s]);go(i+1);r.pop();
  } else {
   for(let j=0;j<(fifo?1:r.length);j++){
    const [item]=r.splice(j,1);c.push([item[0],i,item[1]]);
    go(i+1);c.pop();r.splice(j,0,item);
   }
  }
 }
 go(0);
 return {answers,paths,witness};
}
const groups=new Map();
let counts={tokens:0,total_paths:0,tokens_multiple_paths:0,tokens_multiple_topologies:0,max_topologies:0,fifo_classes:0,fifo_collision_classes:0,collision_classes_with_shared_topology:0,collision_classes_without_shared_topology:0,other_classes_with_ambiguity:0};
for(let i=0;i<65536;i++){
 const w=Array.from({length:8},(_,k)=>(i>>(2*k))&3).reverse(),cl=close(w);
 if(!cl)continue;
 const t=w.slice(0,cl),f=replay(t,true),a=replay(t,false),v=f.answers.values().next().value;
 assert(a.answers.has(v));assert(a.paths!==1||a.answers.size===1);
 const hist=[0,0,0,0];for(const k of t)hist[k]++;
 const key=JSON.stringify([cl,t[0],t.at(-1),hist,f.witness]);
 const group=groups.get(key)??{fifo:new Set(),common:new Set(a.answers),ambiguous:false};
 group.fifo.add(v);group.common=new Set([...group.common].filter(x=>a.answers.has(x)));
 group.ambiguous||=a.answers.size>1;groups.set(key,group);
 counts.tokens++;counts.total_paths+=a.paths;
 counts.tokens_multiple_paths+=+(a.paths>1);counts.tokens_multiple_topologies+=+(a.answers.size>1);
 counts.max_topologies=Math.max(counts.max_topologies,a.answers.size);
}
counts.fifo_classes=groups.size;
for(const g of groups.values()){
 if(g.fifo.size>1){
  counts.fifo_collision_classes++;
  counts.collision_classes_with_shared_topology+=+(g.common.size>0);
  counts.collision_classes_without_shared_topology+=+(g.common.size===0);
 } else counts.other_classes_with_ambiguity+=+g.ambiguous;
}
assert.equal(counts.tokens,13208);assert.equal(counts.fifo_classes,2544);assert.equal(counts.fifo_collision_classes,8);
console.log(JSON.stringify(counts,null,2));