const assert=require('node:assert/strict');
function random(seed){
 let x=seed;
 return ()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return (x>>>0)/4294967296;};
}
const names=['flat','count32','two','two_resetmatched','neutral_fixed','count_fixed','neutral_adapt','count_adapt','oracle'];
const prior=[.25,.25,.5];
function mixWeights(w,p,y,anchor,h=1/16){
 const post=w.map((v,j)=>v*(y?p[j]:1-p[j]));
 const z=post.reduce((a,b)=>a+b,0);
 const next=post.map((v,j)=>(1-h)*v/z+h*anchor[j]);
 assert(Math.abs(next.reduce((a,b)=>a+b,0)-1)<1e-12);
 return next;
}
const scalar=(a,b)=>a.reduce((s,v,j)=>s+v*b[j],0);
function pred(Y,truth){
 let wn=prior.slice(),wc=prior.slice(),w2=[.5,.5],wm=[.5,.5];
 const predictions=[];
 for(let i=0;i<Y.length;i++){
  const a=Y.slice(Math.max(0,i-32),i),p32=(1+a.reduce((n,x)=>n+x,0))/(2+a.length);
  const two=[.8,.2], n=[...two,.5],c=[...two,p32];
  predictions.push([.5,p32,scalar(w2,two),scalar(wm,two),scalar(prior,n),scalar(prior,c),scalar(wn,n),scalar(wc,c),truth[i]]);
  wn=mixWeights(wn,n,Y[i],prior);wc=mixWeights(wc,c,Y[i],prior);w2=mixWeights(w2,two,Y[i],[.5,.5],1/8);wm=mixWeights(wm,two,Y[i],[.5,.5]);
 }
 return predictions;
}
const accum=()=>({n:0,brier:0,ll:0,acc:0});
const result={};
let checks=0;
for(const regime of ['switch8','switch32','iid','stationary60','cycle4']){
 const n=512,step=regime==='switch8'?8:regime==='switch32'?32:0;
 const sums=Object.fromEntries(['all','p80','p20','p50','p60'].map(k=>[k,names.map(accum)]));
 for(let k=1;k<=96;k++){
  const rng=random(k*715149);
  const phase=step?Math.floor(rng()*2*step):regime==='cycle4'?Math.floor(rng()*128):0;
  const trueP=Array.from({length:n},(_,i)=>step?Math.floor((i+phase)/step)%2?.8:.2:regime==='iid'?.5:regime==='cycle4'?[.8,.2,.5,.6][Math.floor((i+phase)/32)%4]:.6);
  const Y=trueP.map(p=>Number(rng()<p));
  const P=pred(Y,trueP),cut=73+(k*37)%(n-74);
  const mutant=Y.map((y,i)=>i<cut?y:1-y);
  assert.deepEqual(P.slice(0,cut+1),pred(mutant,trueP).slice(0,cut+1));checks++;
  for(let i=0;i<n;i++){
   for(const set of ['all',...(regime==='cycle4'?['p'+Math.round(100*trueP[i])]:[])]){
    for(const [j,p] of P[i].entries()){
     let a=sums[set][j];
     a.n++;a.brier+=(p-Y[i])**2;a.ll-=Math.log(Y[i]?p:1-p);
     a.acc+=p===.5?.5:Number(Number(p>.5)===Y[i]);
    }
   }
  }
 }
 result[regime]=Object.fromEntries(Object.entries(sums).filter(([,a])=>a[0].n).map(([k,a])=>[k,Object.fromEntries(a.map((x,j)=>[names[j],{n:x.n,brier:x.brier/x.n,ll:x.ll/x.n,acc:x.acc/x.n}]))]));
}
console.log(JSON.stringify({checks,result},null,2));
