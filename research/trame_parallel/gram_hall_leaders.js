function audit() {
  const N=12,total=3**N,perms=[[1,2,4],[1,4,2],[2,1,4],[2,4,1],[4,1,2],[4,2,1]];
  const pop=x=>(x&1)+((x>>1)&1)+((x>>2)&1);
  function cuts(w){
    let h=[0,0,0],e=[0,0,0],prev=-1,o=[0,0,0,0];
    const tops=v=>{const m=Math.max(...v);return v.reduce((s,x,i)=>s|((x===m?1:0)<<i),0);};
    for(let i=0;i<w.length;i++){
      let j=w[i];h[j]++;e[j]+=j!==prev;prev=j;
      if(h.some(x=>x===0))continue;
      let a=tops(h),b=tops(e),c=1<<j;
      let possible=(a|b|c)===7&&pop(a|b)>=2&&pop(a|c)>=2&&pop(b|c)>=2;
      if(possible!==perms.some(([x,y,z])=>(x&a)&&(y&b)&&(z&c)))throw Error("Hall");
      let noConsensus=!(a&b&c),forced=!(a&b)&&!(a&c)&&!(b&c);
      let strict=forced&&new Set(h).size===3&&new Set(e).size===3;
      [possible&&noConsensus,possible,forced,strict].forEach((q,k)=>{if(q&&!o[k])o[k]=i+1;});
    }
    return o;
  }
  let out={total,counts:[0,0,0,0],advances:0,additional:0,consensusDelays:0,consensusOnly:0,first:[null,null,null,null],example:null};
  for(let i=0;i<total;i++){
    let w=Array.from({length:N},(_,k)=>Math.floor(i/3**(N-k-1))%3),z=cuts(w);
    if(i%127===0){
      if(z.toString()!==cuts(w.map(x=>(x+1)%3)).toString())throw Error("renaming");
      for(let k=3;k<=N;k++)if(cuts(w.slice(0,k)).toString()!==z.map(v=>v>k?0:v).toString())throw Error("causality");
    }
    z.forEach((v,j)=>{if(v){out.counts[j]++;if(out.first[j]===null||v<out.first[j])out.first[j]=v;}});
    let [a,b,c]=z;
    out.advances+=a>0&&c>a;out.additional+=a>0&&!c;out.consensusDelays+=a>b;out.consensusOnly+=!a&&b>0;
    if(a&&(!out.example||a<out.example.cuts[0]))out.example={w,cuts:z};
  }
  if(out.counts[3]!==8220)throw Error("strict baseline");
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
