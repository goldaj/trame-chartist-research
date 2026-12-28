function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
const bits=x=>[x&1,(x>>1)&1,(x>>2)&1],sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i]));
const C=(n,k)=>k<0||k>n?0:k===0||k===n?1:n===3?3:2;
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
let cases=0,distinct=0,rotationPairDiff=0,cells=new Map(),countMarg=new Map();
for(let u=0;u<8;u++)for(let v=0;v<8;v++){
 let a=bits(u),b=bits(v),r=sum(a),n=sum(b),h=dot(a,b),key=r+":"+n;
 let cyc=[0,1,2].map(j=>dot(a,b.map((_,i)=>b[(i+j)%3]))),full=perms.map(p=>dot(a,p.map(i=>b[i])));
 let m=0,seen=new Set(cyc);distinct+=seen.size>1;rotationPairDiff+=cyc[0]!==cyc[1];
 for(let k=0;k<4;k++){
   let f=cyc.filter(x=>x===k).length,g=full.filter(x=>x===k).length,ways=C(r,k)*C(3-r,n-k),den=C(3,n);
   A(2*f===g&&f*den===3*ways,"null distribution");m+=f;
 }
 A(m===3,"normalization");cells.set(key+":"+h,(cells.get(key+":"+h)||0)+1);countMarg.set(key,(countMarg.get(key)||0)+1);cases++;
}
A(cases===64&&cells.size===20&&countMarg.size===16,"support");
let marginals=[];for(let r=0;r<4;r++)for(let n=0;n<4;n++){
 let hs=Array.from({length:Math.min(r,n)-Math.max(0,r+n-3)+1},(_,i)=>i+Math.max(0,r+n-3));
 let den=C(3,n),weights=hs.map(h=>C(r,h)*C(3-r,n-h));A(sum(weights)===den,"mass")
 A(hs.every((h,i)=>cells.get(r+":"+n+":"+h)===C(3,r)*weights[i]),"enumeration joint");
 marginals.push({r,n,legal:hs.length,uniformFineMarginal:hs.length/20,uniformCoarseMarginal:1/16,randomMatching:hs.map((h,i)=>({h,num:weights[i],den}))})
}
let fixtures=0,maxerr=0;
// Compare class-wise aggregation of hierarchical vs coarse Dirichlet, across deterministic synthetic counts.
for(let seed=0;seed<256;seed++){
 for(let r=0;r<4;r++)for(let n=0;n<4;n++){
  let hs=marginals.find(q=>q.r===r&&q.n===n).randomMatching;
  let c=hs.map(q=>(seed*(q.h+1)+7*r+11*n)%23),v=sum(c),alpha=4;
  let post=c.map((z,i)=>z+alpha/16*hs[i].num/hs[i].den);
  maxerr=Math.max(maxerr,Math.abs(sum(post)-(v+alpha/16)));
  A(Math.abs(sum(post)-(v+alpha/16))<1e-12,"aggregation");fixtures++;
 }
}
return {cases,legal:cells.size,distinct,rotationPairDiff,marginals,fixtures,maxerr};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));