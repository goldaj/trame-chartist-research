const P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function exact(x,y){
 let c=P.slice();
 for(let i=0;i<x.length;i++){
  c=c.filter(f=>f[x[i]]===y[i]);
  if(!c.length)return 0;
  if(!c.some(f=>f.every((v,k)=>f[v]===k)))return i+1;
 }
 return 0;
}
function fast(x,y){
 const f=[-1,-1,-1],inv=f.slice();
 for(let i=0;i<x.length;i++){
  const a=x[i],b=y[i];
  if((f[a]>=0&&f[a]!==b)||(inv[b]>=0&&inv[b]!==a))return 0;
  f[a]=b;inv[b]=a;
  if(f.some((v,j)=>v>=0&&f[v]>=0&&f[v]!==j))return i+1;
 }
 return 0;
}
function audit(){
 const N=3**6,w=i=>Array.from({length:6},(_,k)=>Math.floor(i/3**k)%3);
 let n=0,c={},ex, sameHists=0;
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){
  const x=w(i),y=w(j),k=fast(x,y);
  if(k!==exact(x,y))throw Error('mismatch');
  n++;c[k]=(c[k]||0)+1;
  if(k){
   sameHists+=x.slice(0,k).sort().join('')===y.slice(0,k).sort().join('');
   ex??={x:x.join(''),y:y.join(''),k};
  }
 }
 return {checks:n,bins:c,closures:n-c[0],sameHists,ex};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
