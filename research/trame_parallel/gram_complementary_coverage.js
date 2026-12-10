function masks(w,contig=false){
 let a=0,b=0,c=0; const out=[];
 for(let i=0;i<w.length;i++){
  const z=w[i];
  if(contig){
   if(i>=2)c|=1<<(4*w[i-2]+2*w[i-1]+z);
   if(i>=1)b|=1<<(2*w[i-1]+z);
  } else {
   for(let j=0;j<4;j++)if((b>>j)&1)c|=1<<(2*j+z);
   for(let j=0;j<2;j++)if((a>>j)&1)b|=1<<(2*j+z);
  }
  a|=1<<z;out.push([b,c]);
 }
 return out;
}
function cut(a,b){
 for(let i=0;i<a.length;i++){
  const [p,x]=a[i],[q,y]=b[i];
  if(p===15&&q===15&&x!==255&&y!==255&&(x|y)===255)return i+1;
 }
 return 0;
}
function pop(x){let n=0;for(;x;x&=x-1)n++;return n;}
function brute(w,k){
 let b=0,c=0;
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){
  b|=1<<(2*w[i]+w[j]);
  for(let l=j+1;l<k;l++)c|=1<<(4*w[i]+2*w[j]+w[l]);
 }
 return [b,c];
}
function audit(){
 const N=256, w=i=>Array.from({length:8},(_,k)=>(i>>k)&1);
 const M=Array.from({length:N},(_,i)=>masks(w(i)));
 const C=Array.from({length:N},(_,i)=>masks(w(i),true));
 for(let i=0;i<N;i++)for(let k=1;k<=8;k++)if(M[i][k-1].join()!==brute(w(i),k).join())throw Error('enumeration');
 let m={pairs:N*N,noncontig:0,contiguous:0,bins:{},sameCountsDifferent:null,populationOnly:0};
 for(let i=0;i<N;i++){
  let same={};
  for(let j=0;j<N;j++){
   const k=cut(M[i],M[j]),l=cut(C[i],C[j]);m.noncontig+=k>0;m.contiguous+=l>0;m.bins[k]=(m.bins[k]||0)+1;
   if(k){const x=M[i][k-1][1],y=M[j][k-1][1];if(pop(x)===pop(y))m.populationOnly++;}
   let key=pop(j);if(same[key]&&same[key].k!==k)m.sameCountsDifferent??={x:w(i),first:same[key],second:{y:w(j),k}};
   else same[key]={y:w(j),k};
  }
 }
 return m;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
