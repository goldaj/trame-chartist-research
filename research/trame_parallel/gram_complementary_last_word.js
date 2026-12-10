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
 const N=256,w=i=>Array.from({length:8},(_,k)=>(i>>k)&1),M=Array.from({length:N},(_,i)=>masks(w(i)));
 const o={pairs:N*N,closures:0,waitingPairs:0,singlePure:0,singleMixed:0,multiple:0,mixedUniqueDonor:0,mixedShared:0,example:{}};
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){
  const a=M[i],b=M[j],k=cut(a,b);
  if(!k)continue;
  o.closures++;
  const prev=a[k-2][1]|b[k-2][1],last=255^prev;
  if(!last){o.waitingPairs++;continue;}
  if(pop(last)!==1){o.multiple++;continue;}
  if(last&129){o.singlePure++;continue;}
  o.singleMixed++;
  if((a[k-1][1]&last)&&(b[k-1][1]&last))o.mixedShared++;
  else {
   o.mixedUniqueDonor++;
   const donor=a[k-1][1]&last?"first":"second";
   o.example[donor]??={x:w(i),y:w(j),at:k,lastMask:last,donor};
  }
 }
 if(o.closures!==o.waitingPairs+o.singlePure+o.singleMixed+o.multiple||o.singleMixed!==o.mixedShared+o.mixedUniqueDonor)throw Error('partition');
 return o;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
