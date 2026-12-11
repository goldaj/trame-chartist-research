function audit() {
  const pos=Array.from({length:16},(_,i)=>[i>>2,i&3]);
  const dirs=[];for(let a=0;a<8;a++)for(let b=0;b<8;b++)if(a||b)dirs.push(pos.map(([x,y])=>a*x+b*y));
  function status(ids,M){let hi=ids.filter((_,i)=>(M>>i)&1),lo=ids.filter((_,i)=>!((M>>i)&1));
    if(!hi.length||!lo.length)return [true,true];
    const mono=hi.every(a=>lo.every(b=>pos[a][0]>pos[b][0]||pos[a][1]>pos[b][1]));
    return [mono,mono&&dirs.some(d=>Math.min(...hi.map(i=>d[i]))>Math.max(...lo.map(i=>d[i])))];
  }
  let unique=[], counts={},modes={},witness=null;
  for(let a=0;a<16;a++)for(let b=a+1;b<16;b++)for(let c=b+1;c<16;c++)for(let m=0;m<8;m++){
    const is=status([a,b,c],m);
    if(is[0]&&!is[1])unique.push({points:[a,b,c],labels:m});
  }
  for(let a=0;a<16;a++)for(let b=a+1;b<16;b++)for(let c=b+1;c<16;c++)for(let d=c+1;d<16;d++)for(let m=0;m<16;m++){
    const ids=[a,b,c,d],is=status(ids,m);if(!is[0]||is[1])continue;
    let h=0,l=0;
    for(let i=0;i<4;i++){const j=ids.filter((_,k)=>k!==i),w=(m&((1<<i)-1))|((m>>(i+1))<<i);
      if(!status(j,w)[1]){const n=[0,1,2].filter(k=>(w>>k)&1).length;if(n===1)h++;else if(n===2)l++;else throw Error("labels");}}
    if(!h&&!l)throw Error("irreducible four");
    const id=[h,l].join("|");modes[id]=(modes[id]||0)+1;counts[h+l]=(counts[h+l]||0)+1;
    if(!witness&&h+l>=2)witness={points:ids.map(i=>pos[i]),labels:ids.map((_,i)=>(m>>i)&1),hi_root:h,lo_root:l};
  }
  return {unique_triples:unique.length,distribution:counts,root_types:modes,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
