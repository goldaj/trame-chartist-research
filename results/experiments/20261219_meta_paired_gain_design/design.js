function tails(k,p){
 const a=Array(k+1).fill(0);
 if(p===0||p===1)a[p===0?0:k]=1;
 else{
  const m=Math.min(k,Math.floor((k+1)*p));a[m]=1;
  for(let i=m;i>0;i--)a[i-1]=a[i]*i/(k-i+1)*(1-p)/p;
  for(let i=m;i<k;i++)a[i+1]=a[i]*(k-i)/(i+1)*p/(1-p);
 }
 const w=a.reduce((s,v)=>s+v,0);let sum=0;
 const t=Array(k+2).fill(0);
 for(let i=k;i>=0;i--){sum+=a[i];t[i]=sum/w;}
 return t;
}
if(tails(2,.5)[2]!==.25||tails(2,.5)[1]!==.75||tails(5,.5)[5]!==1/32||tails(4,1)[4]!==1)throw Error('fixture');
const out=[];
for(const n of [730,17520])for(const coverage of [.02,.05,.1,.2]){
 const k=Math.round(n*coverage),t=tails(k,.5),c=t.findIndex(v=>v<=.05);
 if(c<=0||t[c-1]<=.05)throw Error('critical');
 const power=[.01,.02].map(g=>{
  const p=(1+g*n/k)/2;
  if(p>1)return null;
  return Math.min(1,Math.max(0,tails(k,p)[c]));
 });
 out.push({n,coverage,k,c,null:t[c],gain_pp:100*(2*c-k)/n,power});
}
console.log(JSON.stringify(out,null,2));
