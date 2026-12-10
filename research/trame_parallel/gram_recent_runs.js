function audit(){
  const N=10,total=3**N;
  function first(w){
    let out=[0,0], last=[0,0,0], f=[0,0,0], r=[0,0,0], prev=-1;
    for(let i=0;i<w.length;i++){
      let j=w[i],o=last.indexOf(Math.min(...last));
      if(last.every(x=>x>0)&&j===o){
        [f,r].forEach((z,k)=>{let v=Math.min(...z);if(z.filter(a=>a===v).length===1&&z[o]!==v&&!out[k])out[k]=i+1;});
      }
      last[j]=i+1; f[j]++; if(j!==prev)r[j]++;prev=j;
    }
    return out;
  }
  let out={total,hour:0,run:0,same:0,advanced:0,delayed:0,added:0,removed:0,singletons:0,examples:{}};
  for(let i=0;i<total;i++){
    let w=Array.from({length:N},(_,k)=>Math.floor(i/3**(N-k-1))%3),[a,b]=first(w);
    const idx=w.flatMap((v,k)=>k===0||w[k-1]!==v?[k]:[]),compressed=idx.map(k=>w[k]);
    let c=first(compressed)[1];
    if((c?idx[c-1]+1:0)!==b)throw Error("compressed clock");
    if(idx.length===w.length){out.singletons++;if(a!==b)throw Error("singleton alias");}
    if(first(w.map(v=>2-v)).toString()!==[a,b].toString()||first(w.map(v=>(v+1)%3)).toString()!==[a,b].toString())throw Error("permutation");
    for(let k=4;k<=N;k++){if(first(w.slice(0,k)).toString()!==[a,b].map(v=>v>k?0:v).toString())throw Error("causality");}
    out.hour+=a>0;out.run+=b>0;
    let key=a===b?"same":a===0?"added":b===0?"removed":a>b?"advanced":"delayed";out[key]++;
    if(a!==b&&!out.examples[key])out.examples[key]={w,a,b};
  }
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
