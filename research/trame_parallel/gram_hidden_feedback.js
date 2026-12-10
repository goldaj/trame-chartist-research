function first(x,y){
 let a=[0,1,2,3],b=a.slice();
 for(let i=0;i<x.length;i++){
  const step=(s,k)=>s.filter(t=>(t>>1)===y[i]).map(t=>2*((t&1)^x[i])+((t>>1)^(k*(t&1))));
  a=step(a,0);b=step(b,1);
  if(Boolean(a.length)!==Boolean(b.length))return [i+1, a.length?1:-1];
  if(!a.length)return [0,0];
 }
 return [0,0];
}
function brute(x,y){
 for(let k=1;k<=x.length;k++){
  const live=[0,1].map(f=>[0,1,2,3].some(z=>{
   let a=z>>1,b=z&1;for(let i=0;i<k;i++){if(a!==y[i])return false;[a,b]=[b^x[i],a^(f?b:0)];}return true;
  }));
  if(live[0]!==live[1])return [k,live[0]?1:-1];
 }
 return [0,0];
}
function audit(){
 const bins={}, n=7, w=i=>Array.from({length:n},(_,j)=>(i>>j)&1);
 for(let i=0;i<1<<n;i++)for(let j=0;j<1<<n;j++){
  const x=w(i),y=w(j),a=first(x,y),b=brute(x,y);
  if(a.join()!==b.join())throw Error('mismatch');
  bins[a]=1+(bins[a]||0);
 }
 const demo=['010','011','0100','001'].map(z=>[z,first(Array(z.length).fill(0),Array.from(z,Number))]);
 return {n:1<<2*n,bins,demo};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
