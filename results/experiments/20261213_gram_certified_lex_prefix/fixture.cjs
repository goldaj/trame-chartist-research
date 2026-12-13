// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const atomic=x=>Array.from({length:x.length-1},(_,i)=>i+1).every(i=>x<x.slice(i)+x.slice(0,i));
const cache=new Map();
function first(w){
 if(cache.has(w))return cache.get(w);
 const good=[];
 for(let m=0;m<2**(w.length-1);m++){
  const g=[];let start=0;
  for(let i=1;i<=w.length;i++)if(i===w.length||(m>>(i-1))&1){
    g.push(w.slice(start,i));start=i;
  }
  if(g.every((x,j)=>atomic(x)&&(!j||g[j-1]>=x)))good.push(g);
 }
 assert.equal(good.length,1);const f=good[0][0];cache.set(w,f);return f;
}
const all=Array.from({length:256},(_,i)=>i.toString(2).padStart(8,"0"));
const pref=new Map();
for(const w of all)for(let k=1;k<=8;k++){
 const p=w.slice(0,k),g=pref.get(p)??new Set();
 g.add(first(w));pref.set(p,g);
}
const result={scanned:all.length,naive_diff_prefixes:0,naive_before_end_words:0,certified_before_end_words:0,certified_with_initial_one:0,certified_with_initial_zero:0,certification_length:{},monotonic_checks:0,examples:{}};
for(const w of all){
 const truth=first(w);let live=null;
 for(let k=1;k<=8;k++){
  const p=w.slice(0,k),set=pref.get(p);
  assert(set.has(truth));
  const naive=first(p);
  if(k<8&&naive!==truth){
   result.naive_diff_prefixes++;
   result.examples.naive??={w,p,naive,final:truth,possible:[...set]};
  }
  const forced=set.size===1&&truth.length<=k ? truth:null;
  if(live){assert.equal(forced,live);result.monotonic_checks++;}
  else if(forced){
   live=forced;
   if(k<8){
    result.certified_before_end_words++;
    if(w[0]==="1")result.certified_with_initial_one++;
    else{
     result.certified_with_initial_zero++;
     result.examples.zero??={w,p,first:forced,possibleBefore:[...pref.get(p.slice(0,-1))]};
    }
   }
   result.certification_length[k]=(result.certification_length[k]??0)+1;
  }
 }
 if(Array.from({length:7},(_,k)=>first(w.slice(0,k+1))).some(x=>x!==truth))result.naive_before_end_words++;
 assert.equal(live,truth);
}
assert.equal(result.certified_with_initial_one,128);
console.log(JSON.stringify(result,null,2));