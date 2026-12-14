const seen=new Map(),choose={};
function opt(p,n,l,h,b){
 if(l>0||h<0)return 1;
 if(!b)return 0;
 const k=[p,n,l,h,b].join('|');
 if(seen.has(k))return seen.get(k);
 const P=p?(opt(p-1,n,l,h-2,b-1)+2*opt(p-1,n,l+1,h,b-1))/3:-1;
 const N=n?(opt(p,n-1,l+2,h,b-1)+2*opt(p,n-1,l,h-1,b-1))/3:-1;
 const v=Math.max(P,N,0);seen.set(k,v);
 choose[k]=P===N?'tie':P>N?'+':'-';
 return v;
}
const Q=[];
for(let b=0;b<=3;b++){
 let sum=0;
 const vals=Array.from({length:7},(_,p)=>{
  const n=6-p,l=p-3*n,h=3*p-n,v=opt(p,n,l,h,b);
  let choose6=1;for(let i=0;i<p;i++)choose6*= (6-i)/(i+1);
  sum+=choose6*v;
  return {p,v,first:choose[[p,n,l,h,b].join('|')]||'done'};
 });
 Q.push({b,ratio:sum/64,count:Math.round(sum/64*46656),byPositive:vals});
}
console.log(JSON.stringify(Q));
