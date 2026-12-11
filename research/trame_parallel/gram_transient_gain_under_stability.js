const W=8,M=[[1,-2,0,1],[1,0,-2,1],[1,0,2,1],[1,2,0,1]];
function cut(w){
 let a=1,b=0,c=0,d=1,seen=0;
 for(let i=0;i<w.length;i++){
  const [p,q,r,z]=M[w[i]],n=i+1,S=2**n;
  [a,b,c,d]=[p*a+q*c,p*b+q*d,r*a+z*c,r*b+z*d];
  const lo=Math.abs(a)+Math.abs(c),hi=Math.abs(b)+Math.abs(d),N=Math.max(lo,hi),T=Math.abs(a+d);
  const stable=T*S<S*S+1;
  if(seen&&stable&&N>S)return {n,age:n-seen,trace:T,norm:N,lead:Math.sign(lo-hi)};
  if(!seen&&stable&&N<=S)seen=n;
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=cut(w);
   counts[q?.n??0]++;rev+=+(q?.n!==cut(w.slice().reverse())?.n);
   const k=w.slice().sort((x,y)=>x-y).join('');
   const g=patterns.get(k)??[null,null];patterns.set(k,g);
   g[+(q!==null)]??={w:w.join(''),q};
   if(!witness&&g[0]&&g[1])witness={key:k,control:g[0],cut:g[1]};
 }
 return {counts,witness,rev};}
const r=audit(); if(r.counts.join()!=='60824,0,0,0,2048,1280,576,496,312'||r.rev!==8456)throw Error('fixture');console.log(JSON.stringify(r));
