function run(a) {
  let s=0,start=0,last=null; const lens=[];
  for(let i=0;i<a.length;i++){
    s+=a[i];
    if(s!==0) continue;
    const d=i+1-start, c=a[start];
    lens.push(d);
    if(last && last.d===d && d>=4 && c===-last.c) return {n:i+1,c,lens};
    last={d,c}; start=i+1;
  }
  return null;
}
const depth=12, matched=[new Map(),new Map()], times={}, found=[];
const seq=(mask,n)=>Array.from({length:n},(_,i)=>(mask>>i)&1?1:-1);
let suffix=0;
for(let m=0;m<2**depth;m++){
  const a=seq(m,depth), r=run(a), rev=run(a.map(x=>-x));
  if(Boolean(r)!==Boolean(rev) || (r&&(r.n!==rev.n||r.c!==-rev.c))) throw Error('parity');
  if(!r) continue;
  const u=a.slice(0,r.n), k=u.filter(x=>x===1).length;
  const sw=u.slice(1).filter((x,i)=>x!==u[i]).length;
  for(let j=0;j<2;j++){
    const s=[r.n,k,sw,j===1?r.lens.join('-'):''].join('|');
    if(!matched[j].has(s)) matched[j].set(s,new Set());
    matched[j].get(s).add(r.c);
  }
  times[r.n]=(times[r.n]||0)+1;
  found.push(r.c);
}
const prefixes=new Set();
for(let m=0;m<2**depth;m++){
 const a=seq(m,depth),r=run(a);
 if(!r) continue;
 const u=a.slice(0,r.n), k=u.join(',');
 if(prefixes.has(k)) continue;
 prefixes.add(k);
 for(let j=0;j<2**(depth-r.n);j++){
   const v=run(u.concat(seq(j,depth-r.n)));
   if(!v||r.n!==v.n||r.c!==v.c)throw Error('suffix');
   suffix++;
 }
}
const result={n:2**depth,emitted:found.length,times,sign:found.reduce((s,x)=>s+x,0),suffix,prefixes:prefixes.size,matched:matched.map(m=>[m.size,[...m.values()].filter(s=>s.size>1).length])};
console.log(JSON.stringify(result));
