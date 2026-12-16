const assert=require('node:assert/strict');
function rng(seed){let x=seed;return()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return(x>>>0)/4294967296;};}
function gen(k,kind,N){
 const random=rng(715149*k), P=[],Y=[],A=[];
 let age=1,bit=Number(random()<.5);
 for(let i=0;i<N;i++){
  const p=kind==='iid'?.5:bit?.8:.2;P.push(p);Y.push(Number(random()<p));A.push(age);
  const haz=kind==='fixed'?Number(age===16):kind==='uniform'?(age>=8?1/(25-age):0):1/16;
  if(random()<haz){bit=1-bit;age=1;}else age++;
 }
 return {P,Y,A};
}
const SIZE=24;
function seq(Y,mode){
 const bins=mode==='simple'?1:SIZE;
 let w=new Float64Array(2*bins);
 w[0]=w[bins]=.5;
 const out=[];
 for(const y of Y){
  let prob=0;
  for(let i=0;i<w.length;i++)prob+=w[i]*(i>=bins?.8:.2);
  out.push(prob);
  const next=new Float64Array(w.length),den=w.reduce((sum,m,i)=>sum+m*(y?(i>=bins?.8:.2):(i>=bins?.2:.8)),0);
  for(let z=0;z<2;z++){
   const L=y?(z?.8:.2):(z?.2:.8);
   for(let j=0;j<bins;j++){
    const mass=w[z*bins+j]*L/den,age=j+1;
    const h=mode==='duration'?(age<8?0:1/(25-age)):1/16;
    next[(1-z)*bins]+=mass*h;
    next[z*bins+Math.min(bins-1,j+1)]+=mass*(1-h);
   }
  }
  assert(Math.abs(next.reduce((a,b)=>a+b,0)-1)<1e-11);w=next;
 }
 return out;
}
const names=['flat','constant','age_control','latent_duration','regime_known'];
const res={};let checks=0,maxMatch=0;
for(const kind of ['fixed','uniform','geometric','iid']){
 const out=Object.fromEntries(['all','early','late'].map(k=>[k,names.map(()=>({n:0,brier:0,ll:0,acc:0}))]));
 for(let k=1;k<=96;k++){
  const {P,Y,A}=gen(k,kind,576),p0=seq(Y,'simple'),p1=seq(Y,'memoryless'),p2=seq(Y,'duration');
  for(let i=0;i<Y.length;i++){
   const diff=Math.abs(p0[i]-p1[i]);assert(diff<1e-11);maxMatch=Math.max(maxMatch,diff);
  }
  const cut=64+(29*k)%450,mut=Y.map((y,i)=>i<cut?y:1-y),pM=seq(mut,'duration');
  assert.deepEqual(p2.slice(0,cut+1),pM.slice(0,cut+1));checks++;
  for(let i=64;i<Y.length;i++){
   const pr=[.5,p0[i],p1[i],p2[i],P[i]];
   for(const g of ['all',...(kind==='iid'?[]:[A[i]<=3?'early':'late'])]){
    pr.forEach((v,j)=>{
     let s=out[g][j];s.n++;s.brier+=(v-Y[i])**2;s.ll-=Math.log(Y[i]?v:1-v);
     s.acc+=Math.abs(v-.5)<=1e-12?.5:Number(Number(v>.5)===Y[i]);
    });
   }
  }
 }
 res[kind]=Object.fromEntries(Object.entries(out).filter(([,v])=>v[0].n).map(([k,v])=>[k,Object.fromEntries(v.map((s,i)=>[names[i],{n:s.n,brier:s.brier/s.n,ll:s.ll/s.n,acc:s.acc/s.n}]))]));
}
console.log(JSON.stringify({checks,maxMatch,result:res},null,2));
