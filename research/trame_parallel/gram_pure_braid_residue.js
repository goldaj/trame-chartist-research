/* node research/trame_parallel/gram_pure_braid_residue.js : fixtures only */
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
 for(let k=0;k<4;k++)if(String(mul(M[k],M[k^1]))!==String(I))throw Error("inverse");
 if(String(mul(mul(M[0],M[2]),M[0]))!==String(mul(mul(M[2],M[0]),M[2])))throw Error("braid relation");
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0,checks=0;
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=front(w);
  counts[q.n]++;rev+=+(q.n!==front(w.slice().reverse()).n);checks+=q.checks;
  const key=w.slice().sort((x,y)=>x-y).join("");
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q.n>0)]??={w:w.join(""),q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,checks,words:4**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
