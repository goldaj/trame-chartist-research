// Run with Node.js. The first two coordinates are the first relationship.
const A=[[0,0],[1,0],[-1,0],[0,1],[0,-1]];
const det=([a,b,c,d])=>a*d-b*c;
const rev=([a,b,c,d])=>[-c,-d,-a,-b];
const key=x=>x.join(',');
function run(){
  const X=A.flatMap(a=>A.map(b=>[...a,...b]));
  const compact=new Map(),sum_sign=new Map();
  for(const z of X){
    const R=rev(z),D=det(z);
    if(key(rev(R))!==key(z)||det(R)!==-D)throw Error('reversal');
    for(const v of X)if(R.reduce((s,q,i)=>s+q*rev(v)[i],0)!==z.reduce((s,q,i)=>s+q*v[i],0))throw Error('isometry');
    for(const [map,k] of [[compact,key([...z.slice(0,3),D])],[sum_sign,key([Math.sign(z[0]+z[2]),Math.sign(z[1]+z[3])])]]){
      if(!map.has(k))map.set(k,[]);
      map.get(k).push(z);
    }
  }
  const pos=X.filter(z=>det(z)>0), neg=X.filter(z=>det(z)<0);
  const corners=[[[1,0,0,1],[-1,0,0,-1]],[[1,0,0,-1],[-1,0,0,1]]];
  for(const [i,pair] of corners.entries()){
    if(pair.some(z=>det(z)!==1-2*i)||pair[0].some((q,j)=>q+pair[1][j]!==0))throw Error('XOR');
  }
  return {words:X.length,positive:pos.length,negative:neg.length,
    zero:X.length-pos.length-neg.length,full_token_count:X.length,
    compact_token_count:compact.size,compact_exact_words:[...compact.values()].filter(z=>z.length===1).length,
    compact_conflict_example:[...compact.values()].find(z=>z.length>1),
    signed_sum_certified:[...sum_sign.values()].filter(z=>new Set(z.map(det)).size===1).reduce((a,b)=>a+b.length,0),
    signed_sum_conflict:[...sum_sign.values()].find(z=>new Set(z.map(det)).size>1)};
}
console.log(JSON.stringify(run(),null,2));
