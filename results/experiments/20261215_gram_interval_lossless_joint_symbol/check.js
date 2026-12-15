// Run with Node.js. Exact lookup for the 25 ordered interval words.
const A=[[0,0],[1,0],[-1,0],[0,1],[0,-1]];
const N=A.length;
function run(){
  const records=[], lost=new Map(), sums=new Map();
  for(let i=0;i<N;i++)for(let j=0;j<N;j++){
    const [a,b]=A[i],[c,d]=A[j];
    const n=i*N+j,det=a*d-b*c;
    const z=[a,b,c,det].join(','),s=i+j;
    if(Math.floor(n/N)!==i||n%N!==j)throw Error('decode');
    records.push({i,j,n,det});
    for(const [m,k] of [[lost,z],[sums,s]]){if(!m.has(k))m.set(k,[]);m.get(k).push(records.at(-1));}
  }
  const pos=records.filter(z=>z.det>0).map(z=>z.n);
  const neg=records.filter(z=>z.det<0).map(z=>z.n);
  const nonseparable=Math.min(...pos)<Math.max(...neg)&&Math.min(...neg)<Math.max(...pos);
  if(!nonseparable)throw Error('ordinal witness moved');
  const collision=[...sums.values()].find(z=>z.some(w=>w.det>0)&&z.some(w=>w.det<0));
  return {bits_joint:Math.ceil(Math.log2(N*N)),bits_separated:2*Math.ceil(Math.log2(N)),
    bits_naive_ternary_fields:4*Math.ceil(Math.log2(3)),codes_joint:records.length,
    codes_destructive:lost.size,destructive_exact:[...lost.values()].filter(z=>z.length===1).length,
    nonseparable,positive_codes:pos,negative_codes:neg,sum_collision:collision,lookup:records};
}
console.log(JSON.stringify(run(),null,2));
