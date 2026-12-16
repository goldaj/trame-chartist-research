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
function hybrid(k,N){
 const random=rng(715149*k),P=[],Y=[],F=[];
 let age=1,bit=Number(random()<.5),phase=Math.floor(random()*192),prev=-1;
 for(let i=0;i<N;i++){
  const family=Math.floor((i+phase)/64)%3;
  if(family!==prev){age=1;prev=family;}
  const p=family===2?.5:bit?.8:.2;
  P.push(p);Y.push(Number(random()<p));F.push(family);
  const haz=family===0?Number(age===16):1/16;
  if(random()<haz){bit=1-bit;age=1;}else age++;
 }
 return {P,Y,F};
}
const names=['flat','constant','duration','equal','learned','hard','delay8','oracle'];
function pred(Y,oracle){
 const simple=seq(Y,'simple'),duration=seq(Y,'duration');
 const expert=simple.map((a,i)=>[.5,a,duration[i]]);
 const now=[1/3,1/3,1/3],lag=now.slice(),P=[];
 for(let i=0;i<Y.length;i++){
  const pred=expert[i];
  const prob=w=>w.reduce((s,v,j)=>s+v*pred[j],0);
  const apply=(w,j)=>{
   if(j<0)return;
   assert(j<i);
   const p=expert[j],r=w.map((v,k)=>v*(Y[j]?p[k]:1-p[k]));
   let den=r.reduce((a,b)=>a+b,0);
   for(let a=0;a<3;a++)w[a]=63*r[a]/(64*den)+1/192;
  };
  apply(now,i-1);apply(lag,i-9);
  let mx=Math.max(...now),ix=now.indexOf(mx);
  P.push([...pred,pred.reduce((s,x)=>s+x,0)/3,prob(now),pred[ix],prob(lag),oracle[i]]);
 }
 return P;
}
let checks=0;const out={};
for(const kind of ['fixed','uniform','geometric','iid','hybrid']){
 const sets=['all',...(kind==='hybrid'?['fixed_phase','geometric_phase','noise_phase']:[])];
 const sums=Object.fromEntries(sets.map(k=>[k,names.map(()=>({n:0,brier:0,ll:0,acc:0}))]));
 for(let k=1;k<=96;k++){
  const {P,Y,F}=kind==='hybrid'?hybrid(k,576):gen(k,kind,576);
  const pp=pred(Y,P),at=64+(29*k)%450;
  const mutant=Y.map((y,i)=>i<at?y:1-y);
  assert.deepEqual(pp.slice(0,at+1),pred(mutant,P).slice(0,at+1));checks++;
  for(let i=64;i<Y.length;i++){
   for(const g of ['all',...(F?[sets[1+F[i]]]:[])]){
    pp[i].forEach((p,j)=>{
     let a=sums[g][j];a.n++;a.brier+=(p-Y[i])**2;a.ll-=Math.log(Y[i]?p:1-p);
     a.acc+=Math.abs(p-.5)<=1e-12?.5:Number(Number(p>.5)===Y[i]);
    });
   }
  }
 }
 out[kind]=Object.fromEntries(Object.entries(sums).map(([k,v])=>[k,Object.fromEntries(v.map((x,j)=>[names[j],{n:x.n,brier:x.brier/x.n,ll:x.ll/x.n,acc:x.acc/x.n}]))]));
}
console.log(JSON.stringify({checks,out},null,2));
