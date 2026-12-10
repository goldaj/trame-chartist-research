function series(x,y){
  let n=x.length,w=[];
  for(let k=1;k<=n;k++){
    let widths=[1,1,1],w3=false,w4=false,margin3=false;
    for(let s=1;s<1<<k;s++){
      let ix=[];for(let i=0;i<k;i++)if((s>>i)&1)ix.push(i);
      let a=true,b=true,c=true;
      for(let i=0;i<ix.length;i++)for(let j=i+1;j<ix.length;j++){
        let A=x[ix[i]]<=x[ix[j]],B=y[ix[i]]<=y[ix[j]];
        a&&=!A;b&&=!B;c&&=!(A&&B);
      }
      const l=ix.length;if(a)widths[0]=Math.max(widths[0],l);
      if(b)widths[1]=Math.max(widths[1],l);if(c)widths[2]=Math.max(widths[2],l);
      if(l===3){w3||=c;margin3||=a||b;}if(l===4)w4||=c;
    }
    const gap=widths[2]>Math.max(widths[0],widths[1]);
    if(gap!==(w4||(w3&&!margin3)))throw Error("capped alias failed");
    w.push({widths,gap,w3,w4,margin3});
  }
  return w;
}
function audit(){
  const X=[2,1,0,2],A=series(X,[1,1,1,0]),B=series(X,[0,1,1,1]);
  const first=(s,k)=>s.findIndex(o=>o[k])+1;
  if(first(A,"gap")!==4||first(A,"w3")!==3||first(B,"gap")!==0)throw Error("fixture");
  let o={total:0,exact:0,threshold3:0,differentFront:0,thresholdNeverExact:0,lateWidth4:0};
  const n=5;
  for(let i=0;i<9**n;i++){
    let x=[],y=[];for(let j=0;j<n;j++){const v=Math.floor(i/9**j)%9;x.push(v%3);y.push(Math.floor(v/3));}
    let a=series(x,y),g=first(a,"gap"),p=first(a,"w3");o.total++;
    o.exact+=Number(g>0);o.threshold3+=Number(p>0);o.differentFront+=Number(g!==p);
    o.thresholdNeverExact+=Number(p>0&&g===0);o.lateWidth4+=Number(g>0&&a[g-1].w4&&a[g-1].margin3);
  }
  return {fixture:A.map(o=>o.widths),control:B.map(o=>o.widths),audit:o};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
