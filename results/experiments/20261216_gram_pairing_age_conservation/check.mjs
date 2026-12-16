// node check.mjs ; exhaustive synthetic test, no market inputs
function* words(n,a=0,b=0,w='') {
  if(b===n){yield w;return;}
  if(a<n) yield* words(n,a+1,b,w+'+');
  if(b<a) yield* words(n,a,b+1,w+'-');
}
function parse(w,lifo){
  const q=[],out=[];
  for(let i=0;i<w.length;i++) if(w[i]==='+') q.push(i);
  else out.push([i,i-(lifo?q.pop():q.shift())]);
  return out;
}
const ages=a=>a.map(x=>x[1]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const sorted=a=>[...a].sort((x,y)=>x-y);
const out=[];
for(const n of [4,5,6]){
  const records=[...words(n)], prefixes=[new Map(),new Map()];
  const f=new Set(),l=new Set(),fh=new Set(),lh=new Set(),means=new Set();
  let orderDiff=0,histDiff=0,pairs=0,maxCmp=0,sqLower=0,alias=null;
  const seen=new Map();
  for(const w of records){
    const traces=[parse(w,false),parse(w,true)], [x,y]=traces.map(ages);
    if(sum(x)!==sum(y)) throw Error('sum not conserved');
    const xf=x.join(),yl=y.join(),xh=sorted(x).join(),yh=sorted(y).join();
    f.add(xf);l.add(yl);fh.add(xh);lh.add(yh);means.add(sum(x));
    if(xf!==yl) orderDiff++;
    if(xh!==yh) histDiff++;
    if(Math.max(...x)>Math.max(...y)) maxCmp++;
    const sq=a=>sum(a.map(t=>t*t));
    if(sq(x)<sq(y)) sqLower++;
    if(sq(x)>sq(y)) throw Error('FIFO not least dispersed');
    if(seen.has(xf) && seen.get(xf).yl!==yl && !alias) alias=[seen.get(xf),{w,xf,yl}];
    seen.set(xf,{w,xf,yl});
    for(let i=0;i<=w.length;i++) for(let k=0;k<2;k++){
      const p=w.slice(0,i), t=JSON.stringify(traces[k].filter(z=>z[0]<i));
      if(JSON.stringify(parse(p,!!k))!==t) throw Error('prefix drift');
      if(prefixes[k].has(p) && prefixes[k].get(p)!==t) throw Error('future rewrite');
      prefixes[k].set(p,t);pairs++;
    }
  }
  out.push({n,words:records.length,prefixComparisons:pairs,uniquePrefixes:prefixes[0].size,
    uniqueCounts:{raw:records.length,countOnly:1,ageSum:means.size,fifoHistogram:fh.size,lifoHistogram:lh.size,fifoSequence:f.size,lifoSequence:l.size},
    orderDiff,histDiff,maxFifoGreater:maxCmp,fifoSquaredAgeLower:sqLower,sameFifoDifferentLifo:alias});
}
console.log(JSON.stringify(out,null,2));
