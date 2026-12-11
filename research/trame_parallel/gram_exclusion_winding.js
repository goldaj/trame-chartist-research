function audit() {
  const edges=(x,a)=>{let b=(a+1)&3;return (x&(1<<a))&&!(x&(1<<b))?((1<<a)|(1<<b)):0;};
  const scan=(w)=>{let x=5,y=5,d=0,p=0,q=0;
    for(let i=0;i<w.length;i++){let a=w[i], b=(a+1)&3;
      const ea=edges(x,a),eb=edges(x,b); p+=Number(!!ea)+Number(!!eb);x^=ea|eb;
      const fa=edges(y,a);y^=fa;const fb=edges(y,b);y^=fb;q+=Number(!!fa)+Number(!!fb);
      if(!d&&x!==y)d=i+1;
      if(d&&x===y)return [i+1,d,x,q-p];
    }return [0,d,0,0];
  };
  let bins=Array(9).fill(0), plain=Array(9).fill(0), seen=new Map(),witness=null,flux={},signedWitness=null,by=new Map();
  for(let n=0;n<65536;n++){let w=Array.from({length:8},(_,j)=>(n>>(2*j))&3);
    const [k,d,x,f]=scan(w);bins[k]++;plain[d]++;
    if(k&&scan(w.slice(0,k)).join()!==[k,d,x,f].join())throw Error("prefix");
    if(k&&scan(w.map((j,i)=>i<k?j:j^3)).join()!==[k,d,x,f].join())throw Error("suffix");
    if(k&&((x.toString(2).match(/1/g)||[]).length!==2))throw Error("conservation");
    if(k){if(f%4)throw Error("winding");
      flux[f]=(flux[f]||0)+1;
      let key=[k,d,x,w.slice(0,k).sort().join("")].join(":");let old=by.get(key);
      if(!signedWitness&&old&&f!==old.f)signedWitness=[old,{w,k,d,x,f}];
      if(!old)by.set(key,{w,k,d,x,f});
    }
    let id=w.slice().sort().join("")+":"+d, prev=seen.get(id);
    if(!witness&&prev&&d&&Boolean(prev.k)!==Boolean(k))witness=[prev,{w,k,d,x}];
    if(!prev)seen.set(id,{w,k,d,x});
  }
  if(!witness)throw Error("missing witness");
  return {bins,plain,flux,signedWitness,words:65536};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
