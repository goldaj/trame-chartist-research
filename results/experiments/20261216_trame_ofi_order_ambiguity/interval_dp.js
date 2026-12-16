let seed=1919;const r=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8)%n;
const quote=()=>[97+r(3),1+r(5),103+r(3),1+r(5)];
const e=(a,b)=>(b[0]>=a[0]?b[1]:0)-(b[0]<=a[0]?a[1]:0)-(b[2]<=a[2]?b[3]:0)+(b[2]>=a[2]?a[3]:0);
function interval(a,g,b){
 const n=g.length,P=1<<n,L=Array(P*n).fill(Infinity),H=Array(P*n).fill(-Infinity);
 for(let j=0;j<n;j++)L[(1<<j)*n+j]=H[(1<<j)*n+j]=e(a,g[j]);
 for(let s=1;s<P;s++)for(let j=0;j<n;j++)if(s>>j&1)for(let k=0;k<n;k++)if(!(s>>k&1)){
  const w=e(g[j],g[k]),u=(s|1<<k)*n+k;L[u]=Math.min(L[u],L[s*n+j]+w);H[u]=Math.max(H[u],H[s*n+j]+w);
 }
 const min=[],max=[];for(let j=0;j<n;j++){min.push(L[(P-1)*n+j]+e(g[j],b));max.push(H[(P-1)*n+j]+e(g[j],b));}
 return [Math.min(...min),Math.max(...max)];
}
function brute(a,g,b){let lo=Infinity,hi=-Infinity;
 function rec(p,m,v){if(m===(1<<g.length)-1){v+=e(p,b);lo=Math.min(lo,v);hi=Math.max(hi,v);return;}for(let j=0;j<g.length;j++)if(!(m>>j&1))rec(g[j],m|1<<j,v+e(p,g[j]));}rec(a,0,0);return [lo,hi];}
let c=0,amb=0;for(let i=0;i<4096;i++){const a=quote(),b=quote(),g=Array.from({length:1+(i%6)},quote);const x=interval(a,g,b),y=brute(a,g,b);if(String(x)!==String(y))throw Error();c++;amb+= +(x[0]<0&&x[1]>0);}
console.log({checked:c,oppositeSigns:amb});
