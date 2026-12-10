function audit(){
  const W=10,total=3**W,I=[1,0,0,1],U=[1,1,0,1],L=[1,0,1,1];
  function mul(a,b){return [(a[0]*b[0]+a[1]*b[2])%3,(a[0]*b[1]+a[1]*b[3])%3,(a[2]*b[0]+a[3]*b[2])%3,(a[2]*b[1]+a[3]*b[3])%3];}
  function cuts(w){
    let A=[I,I],z=[0,0,0];
    for(let i=0;i<w.length;i++){
      let v=w[i];if(!v)continue;
      A[i%2]=mul(v===1?U:L,A[i%2]);
      let a=mul(A[0],A[1]),b=mul(A[1],A[0]);
      const c=a.map((v,j)=>(v-b[j]+3)%3);
      let rank=c.some(x=>x!==0)?(((c[0]*c[3]-c[1]*c[2])%3===0)?1:2):0;
      let fixed=0;
      for(let x=0;x<3;x++)for(let y=0;y<3;y++)if((c[0]*x+c[1]*y)%3===0&&(c[2]*x+c[3]*y)%3===0)fixed++;
      if(fixed!==3**(2-rank))throw Error("kernel");
      [rank===1,rank>0,rank===2].forEach((q,j)=>{if(q&&!z[j])z[j]=i+1;});
    }
    return z;
  }
  let out={total,counts:[0,0,0],removed:0,delayed:0,example:null};
  for(let i=0;i<total;i++){
    let w=Array.from({length:W},(_,k)=>Math.floor(i/3**(W-k-1))%3-1),z=cuts(w);
    if(z.toString()!==cuts(w.map(x=>-x)).toString())throw Error("reflection");
    for(let k=1;k<=W;k++)if(cuts(w.slice(0,k)).toString()!==z.map(v=>v>k?0:v).toString())throw Error("prefix");
    z.forEach((v,j)=>{if(v)out.counts[j]++;});out.delayed+=z[0]>z[1];out.removed+=z[1]>0&&z[0]===0;
    if(z[0]&&z[0]>z[1]&&!out.example)out.example={w,z};
  }
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
