const sign=Math.sign;
function permutations(a){return a.length===0?[[]]:a.flatMap((v,i)=>permutations(a.filter((_,k)=>k!==i)).map(w=>[v,...w]));}
function words(x,y){
 let a=0,b=0,d=0,c=0,f=0,chains=0;
 const dom=(i,j)=>x[i]<x[j]&&y[i]<y[j];
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  const u=sign(x[j]-x[i]),v=sign(y[j]-y[i]);
  a+=u;b+=v;d+=u===v?u:0;c+=Math.abs(u===v?u:0);
  f+=u&&v ? u+v : 0;
 }
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)if(dom(i,j)&&dom(j,k))chains++;
 if(2*d!==f)throw Error('masked identity');
 return {a,b,d,c,chains};
}
const p=permutations([0,1,2,3]),groups=new Map();
let clean=0;
for(const x of p)for(const y of p){
 const v=words(x,y);
 if(2*v.d!==v.a+v.b)throw Error('identity without ties');
 clean++;
 const k=[v.a,v.b,v.c].join(',');
 const g=groups.get(k)??new Map();
 g.set(v.chains,{x,y,...v});groups.set(k,g);
}
const alt=[...groups].filter(([k,g])=>g.size>1);
const ties=words([0,0,0,0],[0,1,2,3]);
if(ties.d===sign(ties.a+ties.b))throw Error('counterexample missed');
console.log(JSON.stringify({clean,groups:groups.size,ambiguous:alt.length,witness:[...alt[0][1].values()],ties}));
