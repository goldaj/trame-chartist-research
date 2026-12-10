function audit(){
  const W=8, total=3**W;
  const count=(r,s)=>r.filter(x=>s(x)).length;
  function verify(w){
    let h=[0];for(let x of w)h.push(h.at(-1)+x);
    let z=Array(6).fill(0);
    for(let n=2;n<h.length;n++){
      const r=h.slice(1,n).map((v,j)=>v*n-h[n]*(j+1));
      let p=count(r,x=>x>0),m=count(r,x=>x<0),eq=r.length-p-m;
      const bStrict=r=>r.some(x=>x>=0)&&r.some(x=>x<=0)&&r.some(x=>x!==0);
      const bTol=r=>r.some(x=>x>0)&&r.some(x=>x<0);
      for(let d=0;d<3;d++){
        let strict=Math.min(p+eq,m+eq,p+m)>d,tol=Math.min(p,m)>d;
        let s=bStrict(r),t=bTol(r);
        if(d>0)for(let i=0;i<r.length;i++){
          let v=r.filter((_,k)=>k!==i);s&&=bStrict(v);t&&=bTol(v);
          if(d>1)for(let j=i+1;j<r.length;j++){let v=r.filter((_,k)=>k!==i&&k!==j);s&&=bStrict(v);t&&=bTol(v);}
        }
        if(s!==strict||t!==tol)throw Error("deletion equivalence");
        if(s&&!z[d])z[d]=n;
        if(t&&!z[3+d])z[3+d]=n;
      }
    }
    return z;
  }
  let out={total,counts:Array(6).fill(0),delayed:Array(6).fill(0),removed:Array(6).fill(0),examples:{}};
  for(let i=0;i<total;i++){
    let w=Array.from({length:W},(_,k)=>Math.floor(i/3**(W-k-1))%3-1),z=verify(w);
    if(z.toString()!==verify(w.map(x=>-x)).toString())throw Error("inversion");
    for(let j=2;j<=W;j++)if(verify(w.slice(0,j)).toString()!==z.map(v=>v>j?0:v).toString())throw Error("causal");
    for(let d=0;d<6;d++){
      let b=z[d<3?0:3];
      out.counts[d]+=z[d]>0;out.delayed[d]+=z[d]>b;out.removed[d]+=b>0&&!z[d];
      if(z[d]>b&&!out.examples[d])out.examples[d]={w,z};
    }
  }
  if(out.counts[0]!==6372||out.counts[3]!==6238)throw Error("baseline");
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
