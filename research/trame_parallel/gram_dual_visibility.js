function audit(){
  const W=8, total=3**W;
  function cut(w){
    let h=[0];for(let x of w)h.push(h.at(-1)+x);
    const dp=Array.from({length:4},()=>[{d:0,b:0}]), out=[0,0,0];
    for(let k=1;k<h.length;k++){
      for(let arm=0;arm<4;arm++){
        let s=arm%2===0?1:-1, strict=arm<2,d=Infinity,b=0;
        for(let i=0;i<k;i++){
          let ok=true;for(let j=i+1;j<k;j++){
            let u=s*((h[k]-h[i])*(j-i)-(h[j]-h[i])*(k-i));
            if(u<0||(strict&&u===0)){ok=false;break;}
          }
          if(!ok)continue;
          let q=dp[arm][i],m=q.b|(i?1<<i:0);
          if(q.d+1<d){d=q.d+1;b=m;}else if(q.d+1===d)b&=m;
        }
        dp[arm].push({d,b});
      }
      let [u,v,x,y]=dp.map(a=>a[k].b);
      [u&&v&&!(u&v),u&&v,x&&y&&!(x&y)].forEach((q,i)=>{if(q&&!out[i])out[i]=k;});
    }
    return out;
  }
  let out={total,counts:[0,0,0],againstCoexistence:[0,0,0],againstInclusive:[0,0,0,0,0],examples:{}};
  for(let i=0;i<total;i++){
    let w=Array.from({length:W},(_,k)=>Math.floor(i/3**(W-k-1))%3-1),z=cut(w),[a,b,c]=z;
    for(let v of [w.map(x=>-x),w.map(x=>x+5)])if(cut(v).toString()!==z.toString())throw Error("invariance");
    for(let k=1;k<=W;k++)if(cut(w.slice(0,k)).toString()!==z.map(v=>v>k?0:v).toString())throw Error("causality");
    z.forEach((v,j)=>{if(v)out.counts[j]++;});
    if(b)out.againstCoexistence[a===0?0:a>b?1:2]++;
    let t=a===c?0:a===0?1:c===0?2:a>c?3:4;out.againstInclusive[t]++;
    if((a||b||c)&&!out.examples[z.toString()])out.examples[z.toString()]=w;
  }
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
