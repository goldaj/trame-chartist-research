const A=[-2,-1,1,2],mm=new Map();
for(let i=0;i<256;i++){
 const w=Array.from({length:4},(_,j)=>A[(i>>(2*j))&3]).sort((a,b)=>a-b),k=w.join(",");
 if(mm.has(k))mm.get(k).mult++;else mm.set(k,{w,mult:1});
}
const blocks=[...mm.values()];
function cuts(b){
 let lo=0,hi=0,loWeak=0,hiWeak=0,real=0,med=0,prev=0;
 const k=[0,0,0,0,0];let opp=0;
 for(let i=0;i<3;i++){
  const [a,m,x,z]=b[i].w;
  lo+=a+2*m+z;hi+=a+m+2*z;real+=a+m+x+z;med+=m;loWeak+=3*a+z;hiWeak+=a+3*z;
  const cert=lo>0?1:hi<0?-1:0;
  if(i>=1){
   if(!k[0]&&cert&&!prev){k[0]=i+1;opp=+(med*cert<0);}
   if(!k[1]&&cert)k[1]=i+1;
   if(!k[2]&&(loWeak>0||hiWeak<0))k[2]=i+1;
   if(!k[3]&&med!==0)k[3]=i+1;
   if(!k[4]&&real!==0)k[4]=i+1;
  }
  if(cert&&cert!==Math.sign(real))throw Error("bound does not cover ground truth");
  prev=cert;
 }
 return [k,opp];
}
function audit(){
 const D=new Map();
 for(const {w} of blocks){
  const k=[w[0],w[1],w[3]].join(",");
  if(!D.has(k))D.set(k,new Set());
  D.get(k).add(w.reduce((a,b)=>a+b));
 }
 const L=[...D.entries()].map(([k,set])=>({w:k.split(",").map(Number),set:[...set]}));
 let checks=0,ambiguous=0,withoutZero=0,signAmbiguousWithoutZero=0;
 for(let a of L)for(let b of L)for(let c of L){
  const [lo,hi]=[a,b,c].reduce(([lo,hi],{w:[p,m,z]})=>[lo+p+2*m+z,hi+p+m+2*z],[0,0]);
  const sums=a.set.flatMap(x=>b.set.flatMap(y=>c.set.map(z=>x+y+z)));
  if(lo!==Math.min(...sums)||hi!==Math.max(...sums))throw Error("nonexact");
  checks++;
  if(lo<=0&&hi>=0){ambiguous++;if(!sums.includes(0)){withoutZero++;if(lo<0&&hi>0)signAmbiguousWithoutZero++;}}
 }
 let originals=0,mirrors=0,different=0,both=0;
 for(let a of blocks)for(let b of blocks)for(let c of blocks){
  const b0=[a,b,c],b1=b0.map(x=>({w:x.w.map(v=>-v).reverse()}));
  const [[x]]=cuts(b0),[[y]]=cuts(b1),w=a.mult*b.mult*c.mult;
  if(x)originals+=w;if(y)mirrors+=w;if(x&&y)both+=w;if(x!==y)different+=w;
 }
 return {checks,ambiguous,withoutZero,signAmbiguousWithoutZero,originals,mirrors,different,both};
}
console.log(JSON.stringify(audit(),null,2));