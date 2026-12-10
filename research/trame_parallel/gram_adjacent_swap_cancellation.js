function cut(x,y){
 let imbalance=0, area=0, flips=0, signed=0;
 for(let i=0;i<x.length;i++){
  const diff=x[i]-y[i];imbalance+=diff;flips+=Math.abs(diff);area+=Math.abs(imbalance);signed+=imbalance;
  if(!imbalance&&flips&&area>flips)return [i+1,area,flips,signed];
 }
 return [0,0,0,0];
}
function brute(x,y){
 for(let k=1;k<=x.length;k++){
  const a=[],b=[];let h=0;
  for(let i=0;i<k;i++){if(x[i])a.push(i);if(y[i])b.push(i);h+=x[i]!==y[i];}
  if(a.length!==b.length)continue;
  const u=a.reduce((s,j,i)=>s+Math.abs(j-b[i]),0);
  if(u>h)return [k,u,h,a.reduce((s,j,i)=>s+b[i]-j,0)];
 }
 return [0,0,0,0];
}
function audit(){
 const N=512,w=i=>Array.from({length:9},(_,k)=>(i>>k)&1);
 let one=0,two=0,bins={},m=new Map(),pair;
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){
  const x=w(i),y=w(j),[k,abs,edit,sgn]=cut(x,y);
  if(!k)continue;
  const other=(abs-Math.abs(sgn))/2;
  let p=0,q=0,s=0;
  for(let t=0;t<k;t++){s+=x[t]-y[t];p+=Math.max(s,0);q+=Math.max(-s,0);}
  if(other!==Math.min(p,q))throw Error('opposition');
  if(other>0)two++;else one++;
  bins[other]=1+(bins[other]||0);
  const key=[k,abs,edit].join(',');
  const o={x:x.join(''),y:y.join(''),k,abs,edit,sgn,other};
  if(m.has(key)&&Boolean(m.get(key).other)!==Boolean(other))pair??=[m.get(key),o];
  else m.set(key,o);
 }
 return {checks:N*N,one,two,bins,pair};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
