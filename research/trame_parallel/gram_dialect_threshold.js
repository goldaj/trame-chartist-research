/* Earliest split threshold whose local dialects are feasible but global is not. */
function scan(w,flip=false){
  const hi=[Infinity,Infinity],lo=[-Infinity,-Infinity];let first=0,broken=0,strict=0;
  for(let i=0;i<w.length;i++){
    const [a,y,k0]=w[i];const k=flip?i%2:k0;
    if(y)hi[k]=Math.min(hi[k],a);else lo[k]=Math.max(lo[k],a);
    const pool=Math.max(...lo)-Math.min(...hi);
    if(pool>=0&&!broken)broken=i+1;
    const support=hi.every(Number.isFinite)&&lo.every(Number.isFinite);
    const local=lo.every((x,j)=>x<hi[j]);
    if(support&&local&&pool>=0&&!first)first=i+1;
    if(support&&local&&pool>0&&!strict)strict=i+1;
  }
  return {first,broken,strict};
}
function decompose(v,L){return [v%L,(v/L|0)%2,v/(2*L)|0];}
function audit(){
  let s=20261210;
  const rand=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return ((s>>>8)%16);};
  const c={three_ranks:{words:12**4 },four_ranks:{words:16**4},draw10:{words:4096}}, witnesses={};
  for(const [name,z] of Object.entries(c)){
    for(let i=0;i<z.words;i++){
      const n=name==="draw10"?10:4,L=name==="three_ranks"?3:4,base=4*L;
      const w=Array.from({length:n},(_,k)=>decompose(n===4?Math.floor(i/base**(n-1-k))%base:rand(),L));
      const a=scan(w),b=scan(w,true);
      if(a.first&&(!a.broken||a.first<a.broken)||a.strict&&(!a.first||a.strict<a.first))throw Error("nesting");
      for(const [q,hit] of Object.entries({split:a.first,plain:a.broken,strict:a.strict,clock:b.first,changed:a.first!==b.first}))
        z[q]=(z[q]||0)+!!hit;
      if(a.first&&scan(w.slice(0,a.first)).first!==a.first)throw Error("prefix");
      if(a.first&&!b.first&&!witnesses[name])witnesses[name]={w,a,b};
    }
  }
  if(!witnesses.three_ranks||!witnesses.four_ranks||!witnesses.draw10||c.three_ranks.strict||!c.four_ranks.strict)throw Error("no witness");
  return {counts:c,witnesses};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
