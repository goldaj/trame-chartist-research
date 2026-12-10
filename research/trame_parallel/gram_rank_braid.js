function audit(){
  const W=12,total=3**W;
  const rank=(p,q,r)=>{
    if(p===q||q===r||p===r)return null;
    return p>q?(q>r?[0,1,2]:p>r?[0,2,1]:[2,0,1]):(p>r?[1,0,2]:q>r?[1,2,0]:[2,1,0]);
  };
  function cuts(w){
    let out=[0,0,0],h=[0,0,0],e=[0,0,0],r=[0,0,0],prev=-1;
    for(let i=0;i<w.length;i++){
      let j=w[i];h[j]++;e[j]+=j!==prev;r[j]=i+1;prev=j;
      if(i<5||r.some(x=>x===0))continue;
      let a=rank(...h),b=rank(...e),c=rank(...r);
      if(!a||!b)continue;
      if(!out[2])out[2]=i+1;
      let different=k=>a[k]!==b[k]&&a[k]!==c[k]&&b[k]!==c[k];
      if(different(0)&&!out[1])out[1]=i+1;
      if(different(0)&&different(1)&&different(2)&&!out[0])out[0]=i+1;
    }
    return out;
  }
  let out={total,counts:[0,0,0],delays:[0,0],removed:[0,0],byLength:Array.from({length:3},()=>Array(W+1).fill(0)),example:null};
  for(let i=0;i<total;i++){
    let w=Array.from({length:W},(_,k)=>Math.floor(i/3**(W-k-1))%3),z=cuts(w);
    if(i%127===0){
      if(z.toString()!==cuts(w.map(x=>(x+1)%3)).toString()||z.toString()!==cuts(w.map(x=>2-x)).toString())throw Error("renaming");
      for(let k=6;k<=W;k++)if(cuts(w.slice(0,k)).toString()!==z.map(v=>v>k?0:v).toString())throw Error("causality");
    }
    if(z[0]&&(!out.example||z[0]<out.example.z[0]))out.example={w,z};
    z.forEach((v,j)=>{if(v)out.counts[j]++;out.byLength[j][v]++;});
    for(let j=0;j<2;j++){out.delays[j]+=z[0]>z[j+1];out.removed[j]+=!z[0]&&z[j+1]>0;}
  }
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
