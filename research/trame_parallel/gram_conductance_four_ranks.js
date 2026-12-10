function profiles(n){
 const arr=[];
 for(let a=0;a<=n;a++)for(let b=0;b<=n-a;b++)for(let c=0;c<=n-a-b;c++){
  const h=[a,b,c,n-a-b-c];
  arr.push({h,min:h.findIndex(x=>x>0)+1,H:12*a+6*b+4*c+3*h[3],A:a+2*b+3*c+4*h[3]});
 }
 return arr;
}
function audit(){
 let n=0, firstTie=null, firstStrict=null, by=[];
 for(let k=1;k<=16;k++){
  const p=profiles(k);let tie=0,strict=0,opposed=0;
  for(const a of p)for(const b of p){
   if(!(a.min<b.min&&a.H<b.H))continue;
   opposed++;
   if(a.A===b.A){tie++;firstTie??={k,a,b};}
   if(a.A<b.A){strict++;firstStrict??={k,a,b};}
  }
  n+=p.length*p.length;by.push({k,tie,strict,opposed});
 }
 const w=firstStrict;
 const word=h=>h.flatMap((m,i)=>Array(m).fill(i+1));
 const x=word(w.a.h),y=word(w.b.h);
 function path(x,y){
  let a=5,b=5,h=0,s=0,agree=0,r=null;
  for(let i=0;i<x.length;i++){
   a=Math.min(a,x[i]);b=Math.min(b,y[i]);h+=12/x[i]-12/y[i];s+=y[i]-x[i];
   const q=Math.sign(b-a);
   if(q*h>0&&!agree)agree=i+1;
   if(agree&&q*h<0&&q*s>0&&!r)r={i:i+1,agree,s,h};
  }
  return r;
 }
 const planted=path(x,y);
 if(!planted)throw Error('no causal witness');
 return {n,firstTie,firstStrict,witness:{x,y,...planted},by};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
