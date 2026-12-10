function audit() {
  const N=10, total=3**N;
  const comps=[[[0,0]]];
  // Each pair is a complete boundary bitset and a tile count.
  for(let n=1;n<=N;n++){
    comps.push([2,3].flatMap(d=>n<d?[]:comps[n-d].map(([m,k])=>[m|(1<<n),k+1])));
  }
  function cuts(w){
    let out=[0,0,0],div=false;
    for(let n=1;n<=w.length;n++){
      div ||= w[n-1]!==w[0];if(!div||n<4)continue;
      let p=[[],[]];
      for(const [m,k] of comps[n]){
        let a=0,ok=true;
        for(let b=1;b<=n;b++)if(m&(1<<b)){if(w[a]!==w[b-1]){ok=false;break;}a=b;}
        if(ok)p[k%2].push(m^(1<<n));
      }
      if (!p[0].length||!p[1].length)continue;
      let dis=0,both=0;
      for(let x of p[0])for(let y of p[1]){if(x&y)both++;else dis++;}
      [true,dis>0,both===0].forEach((q,j)=>{if(q&&!out[j])out[j]=n;});
    }
    return out;
  }
  let out={total,counts:[0,0,0],weakDelayed:0,strongDelayed:0,weakRemoved:0,strongRemoved:0,examples:{}};
  for(let i=0;i<total;i++){
    let w=Array.from({length:N},(_,k)=>Math.floor(i/3**(N-k-1))%3-1),c=cuts(w);
    if(c.toString()!==cuts(w.map(x=>-x)).toString())throw Error("sign inversion");
    for(let k=4;k<=N;k++)if(c.map(v=>v>k?0:v).toString()!==cuts(w.slice(0,k)).toString())throw Error("causality");
    c.forEach((v,j)=>{if(v)out.counts[j]++;});
    if(c[1]>c[0])out.weakDelayed++;
    if(c[2]>c[0])out.strongDelayed++;
    if(c[0]&&!c[1])out.weakRemoved++;
    if(c[0]&&!c[2])out.strongRemoved++;
    if(c[0]&&!out.examples[c.toString()])out.examples[c.toString()]=w;
  }
  if(out.counts[0]!==294)throw Error("reproduce H1-1019");
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
