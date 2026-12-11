/* node research/trame_parallel/valid_braid_parity.js : fixtures only */
const W=8, M=[[1,1,0,1],[1,-1,0,1],[1,0,-1,1],[1,0,1,1]],I=[1,0,0,1];
function mul(a,b){return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]]}
function front(w){
 const p=[0,1,2],e=[0,0];let m=I,seen=false,checks=0;
 for(let i=0;i<w.length;i++){
  const z=w[i],k=z>>1;[p[k],p[k+1]]=[p[k+1],p[k]];
  e[k]+=z%2?-1:1;
  m=mul(m,M[z]);if(m[0]*m[3]-m[1]*m[2]!==1)throw Error("determinant");
  checks++;
  if(p[0]===0&&p[1]===1){
   if(seen&&e[0]===0&&e[1]===0&&String(m)!==String(I))return {n:i+1,m,checks};
   seen=true;
  }
 }
 return {n:0,m:I,checks};
}
function audit(){
 const X=[[0,1],[1,1],[1,0]];
 function perm(m){return X.map(([x,y])=>X.findIndex(([u,v])=>((m[0]*x+m[1]*y)&1)===u&&((m[2]*x+m[3]*y)&1)===v))}
 let full=0,closures=0,permReturns=0;const len={},norms={},traces={};
 for(let k=0;k<4**W;k++){
  const w=Array.from({length:W},(_,i)=>(k>>2*i)&3),p=[0,1,2],e=[0,0];let m=I,prev=false,hit=0;
  for(let n=1;n<=W;n++){
   const z=w[n-1],s=z>>1;[p[s],p[s+1]]=[p[s+1],p[s]];
   e[s]+=z%2?-1:1;
   m=mul(m,M[z]);const q=perm(m);if(String(p)!==String(q))throw Error("permutation mismatch");
   const even=(m[0]&1)===1&&(m[3]&1)===1&&(m[1]&1)===0&&(m[2]&1)===0;
   if(even!==(p[0]===0&&p[1]===1))throw Error("identity mismatch");
   full++;permReturns+=+even;
   if(!hit&&prev&&even&&e[0]===0&&e[1]===0&&String(m)!==String(I)){
    hit=n;closures++;len[n]=(len[n]||0)+1;
    const N=m.reduce((s,x,i)=>s+Math.abs(x-I[i]),0),T=m[0]+m[3];
    norms[N]=(norms[N]||0)+1;traces[T]=(traces[T]||0)+1;
   }
   prev||=even;
  }
  if(hit!==front(w).n)throw Error("cut mismatch");
 }
 return {full,closures,permReturns,len,norms,traces};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
