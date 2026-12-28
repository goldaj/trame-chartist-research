// Synthetic exhaustive support quotient. No market data.
function run(){
  const masks=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++){let m=[a,b,c];if(m.some(x=>x&1)&&m.some(x=>x&2))masks.push(m)}
  const compress=m=>{const U=m.filter(x=>x&2).length,D=m.filter(x=>x&1).length,E=m.filter(x=>x).length,X=m.filter(x=>x===1||x===2).length;return [U,D,E,X>0?1:0]}
  let n=0;const pairs=new Set(),triples=new Set(),quad=new Set(),conditional=new Map(),witness={};
  for(const a of masks)for(const b of masks)for(const c of masks){
    let v=[a,b,c].map(compress),[U,D,E,K]=[0,1,2,3].map(i=>v.reduce((s,x)=>s+x[i],0));
    const A=U-D,S=U+D,X=2*E-S,Xu=(X+A)/2,Xd=(X-A)/2;
    if((S+A)/2!==U||(S-A)/2!==D||Xu!==[a,b,c].flat().filter(x=>x===2).length||Xd!==[a,b,c].flat().filter(x=>x===1).length)throw Error("identity");
    if(K> X || X>3*K || X<0 || E<3 || U<3 ||D<3)throw Error("bounds");
    const P=[A,S].join(","),T=[A,S,E].join(","),Q=[A,S,E,K].join(",");
    pairs.add(P);triples.add(T);quad.add(Q);const old=conditional.get(T);
    if(old&&old.K!==K&&!witness.K)witness.K={aggregate:T,first:old,second:{K,masks:[a,b,c]}};
    if(!old)conditional.set(T,{K,masks:[a,b,c]});
    n++;
  }
  const byPair=new Map();
  for(const t of triples){const [A,S,E]=t.split(",").map(Number),k=A+","+S;const v=byPair.get(k)||new Set();v.add(E);byPair.set(k,v)}
  return {singleMasks:masks.length,worlds:n,pairSupport:pairs.size,tripleSupport:triples.size,quadSupport:quad.size,pairsWithDifferentEvents:[...byPair.values()].filter(x=>x.size>1).length,witness,nominalPair:13*13,nominalTriple:13*13*7,nominalQuad:13*13*7*4}
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
