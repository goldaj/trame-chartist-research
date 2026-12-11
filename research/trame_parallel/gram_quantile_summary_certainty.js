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
function sweep(){
 const counts=Array(5).fill(0),diff=Array(5).fill(0),times={},example={};
 let words=0,conditionalOpp=0;
 for(let a of blocks)for(let b of blocks)for(let c of blocks){
  const n=a.mult*b.mult*c.mult,[k,o]=cuts([a,b,c]);words+=n;
  k.forEach((v,j)=>{if(v)counts[j]+=n;if(v!==k[0])diff[j]+=n});
  if(k[0])times[k[0]]=(times[k[0]]??0)+n;
  if(o){conditionalOpp+=n;example.median??=[a.w,b.w,c.w];}
 }
 return {ordered_words:words,class_count:blocks.length**3,counts,diff,times,conditionalOpp,example};
}
console.log(JSON.stringify(sweep(),null,2));