function parseTable(b){
  const a=[0,1,1],N=1<<(a.length*b.length), cache=new Map();
  function step(m,s){
    const key=2*m+s;
    if(cache.has(key))return cache.get(key);
    let n=0;
    for(let i=0;i<3;i++)for(let j=0;j<5;j++)if(m&(1<<(5*i+j))){
      if(a[i]===s)n|=1<<(5*((i+1)%3)+j);
      if(b[j]===s)n|=1<<(5*i+(j+1)%5);
    }
    cache.set(key,n);return n;
  }
  return w=>{
    let m=N-1;
    for(let k=0;k<w.length;k++){
      m=step(m,Number(w[k]));if(m===0)break;
      if(!(m&(m-1)))continue;
      const a=!!step(m,0),b=!!step(m,1);
      if(a!==b)return [k+1,Number(b)];
    }
    return [0,0];
  };
}
function audit(){
  let out={};
  for(const [name,b] of [["grouped",[0,0,0,1,1]],["spaced",[0,0,1,0,1]]]){
    const f=parseTable(b),g=parseTable([...b.slice(1),b[0]]),N=2**12,words=new Set(),cells=new Map();
    let closed=0,repeat=0,invert=0;
    for(let i=0;i<N;i++){
      const w=i.toString(2).padStart(12,"0"),[k,p]=f(w),[k1,p1]=g(w);
      if(k!==k1||p!==p1)throw Error('phase');
      if(!k)continue;
      if(f(w.slice(0,k)).join()!==[k,p].join()||f(w.slice(0,k-1))[0])throw Error('prefix');
      closed++;if(p===Number(w[k-1]))repeat++;else invert++;
      const prefix=w.slice(0,k);if(words.has(prefix))continue;words.add(prefix);
      const key=[k,prefix.split("1").length-1,prefix.slice(-2)].join(':');
      const cell=cells.get(key)||[null,null];
      cell[p]??=prefix;cells.set(key,cell);
    }
    const conflicts=[...cells.entries()].filter(x=>x[1][0]!==null&&x[1][1]!==null);
    conflicts.sort((a,b)=>a[1][0].length-b[1][0].length);
    out[name]={closed,repeat,invert,prefixes:words.size,cells:cells.size,conflicts:conflicts.length,shortest:conflicts[0]??null};
  }
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
