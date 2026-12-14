const seen=[new Map(),new Map(),new Map(),new Map()];
let N=0,emit=0;
for(let n=8;n<=12;n++){
 for(let m=0;m<2**n;m++){
  const a=Array.from({length:n},(_,i)=>(m>>i)&1?1:-1);
  let c=0, j=0, prev=null, last=null, at=null, sw=0;
  const counts={};
  for(let i=0;i<n;i++){
   if(i&&a[i]!==a[i-1])sw++;
   c+=a[i];
   if(c)continue;
   prev=last;
   last={d:i+1-j,s:a[j],t:i+1};
   j=i+1;
   const k=[last.d,last.s].join(':');
   counts[k]=1+(counts[k]||0);
   if(at===null&&prev&&last.d>=4&&prev.d===last.d&&prev.s===-last.s)at=i+1;
  }
  const y=at===n; N++; emit+=Number(y);
  const K=[n,c,sw,a[0],a[n-1]].join('|');
  const C=Object.keys(counts).sort().map(k=>[k,counts[k]]);
  const P=JSON.stringify([prev,last,j===n].map(v=>typeof v==='object'&&v?[v.d,v.s]:v));
  const keys=[K,K+'|'+JSON.stringify(C),K+'|'+JSON.stringify(C)+'|'+P,K+'|'+JSON.stringify(C)+'|'+P+'|'+Number(at!==null&&at<n)];
  for(let i=0;i<keys.length;i++){
   const k=keys[i];
   const p=seen[i].get(k)||[0,0];
   p[Number(y)]++;
   seen[i].set(k,p);
  }
 }
}
console.log(JSON.stringify({N,emit,witnesses:seen.map(m=>({cells:m.size,ambiguous:[...m.values()].filter(x=>x[0]&&x[1]).length,minErrors:[...m.values()].reduce((s,x)=>s+Math.min(...x),0)}))}));
