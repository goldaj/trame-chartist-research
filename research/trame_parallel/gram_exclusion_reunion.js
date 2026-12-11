function audit() {
  const edges=(x,a)=>{let b=(a+1)&3;return (x&(1<<a))&&!(x&(1<<b))?((1<<a)|(1<<b)):0;};
  const scan=(w)=>{let x=5,y=5,d=0;
    for(let i=0;i<w.length;i++){let a=w[i], b=(a+1)&3;
      x^=edges(x,a)|edges(x,b); y^=edges(y,a); y^=edges(y,b);
      if(!d&&x!==y)d=i+1;
      if(d&&x===y)return [i+1,d,x];
    }return [0,d,0];
  };
  let bins=Array(9).fill(0), plain=Array(9).fill(0), seen=new Map(),witness=null;
  for(let n=0;n<65536;n++){let w=Array.from({length:8},(_,j)=>(n>>(2*j))&3);
    const [k,d,x]=scan(w);bins[k]++;plain[d]++;
    if(k&&scan(w.slice(0,k)).join()!==[k,d,x].join())throw Error("prefix");
    if(k&&scan(w.map((j,i)=>i<k?j:j^3)).join()!==[k,d,x].join())throw Error("suffix");
    if(k&&((x.toString(2).match(/1/g)||[]).length!==2))throw Error("conservation");
    let id=w.slice().sort().join("")+":"+d, prev=seen.get(id);
    if(!witness&&prev&&d&&Boolean(prev.k)!==Boolean(k))witness=[prev,{w,k,d,x}];
    if(!prev)seen.set(id,{w,k,d,x});
  }
  if(!witness)throw Error("missing witness");
  return {bins,plain,witness,words:65536};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
