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
 const N=256,w=i=>Array.from({length:8},(_,k)=>(i>>k)&1);let bins={},zeroMoment=0,witness;
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){
  const x=w(i),y=w(j),a=cut(x,y),b=brute(x,y);
  if(a.join()!==b.join())throw Error('mismatch');
  const k=a[0];bins[k]=(bins[k]||0)+1;
  if(k&&a[3]===0){zeroMoment++;witness??={x:x.join(''),y:y.join(''),cut:a};}
 }
 return {checks:N*N,bins,zeroMoment,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
