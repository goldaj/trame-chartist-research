const N=6, seq=(n)=>n===0?[[]]:seq(n-1).flatMap(a=>[-1,0,1].map(x=>[...a,x]));
const ps=seq(N), arms={shape:new Map(),first:new Map(),sum:new Map()};
let seen=0,sumSealedAtFirst=0;
for(const a of ps){
 const i=a.findIndex(v=>v!==0), f=i<0?0:a[i], s=Math.sign(a.reduce((x,y)=>x+y,0)), k=a.map(x=>x*f).join(",");
 const keys={shape:k,first:k+"|"+Number(f>0),sum:k+"|"+Number(s>0)};
 for(const [arm,key] of Object.entries(keys)){
   const map=arms[arm], c=map.get(key)||{n:0,s:new Set(),f:new Set()};
   c.n++;c.s.add(s);c.f.add(f);map.set(key,c);
 }
 if(i>=0){seen++; if(N-i-1<Math.abs(f))sumSealedAtFirst++;}
}
const out={n:ps.length, nonflat:seen,sumSealedAtFirst,arms:{}};
for(const [arm,map] of Object.entries(arms)){
 const g=[...map.values()], mass=(p)=>g.filter(p).reduce((a,c)=>a+c.n,0);
 out.arms[arm]={cells:g.length,exact:mass(c=>c.n===1),endSign:mass(c=>c.s.size===1),firstSign:mass(c=>c.f.size===1)};
}
if(out.arms.first.exact!==ps.length || seen!==ps.length-1)throw Error("fixture invariant");
console.log(JSON.stringify(out,null,2));
