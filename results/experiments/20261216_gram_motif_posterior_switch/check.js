const assert=require('node:assert/strict');
function random(seed){
 let x=seed;
 return ()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return (x>>>0)/4294967296;};
}
const names=['flat','hard','mix','count5','count32','oracle'];
function pred(Y,truth){
 let state=.5;const predictions=[];
 for(let i=0;i<Y.length;i++){
  const prior=state*(15/16)+(1-state)/16;
  const beta=k=>{
   const a=Y.slice(Math.max(0,i-k),i);
   return (1+a.reduce((n,x)=>n+x,0))/(2+a.length);
  };
  predictions.push([.5,prior===.5?.5:prior>.5?.8:.2,.2+.6*prior,beta(5),beta(32),truth[i]]);
  const L=Y[i]?.8:.2,R=Y[i]?.2:.8;
  state=prior*L/(prior*L+(1-prior)*R);
 }
 return predictions;
}
const accum=()=>({n:0,brier:0,ll:0,acc:0});
const result={};
let checks=0;
for(const regime of ['switch8','switch32','iid','stationary60']){
 const n=512,step=regime==='switch8'?8:regime==='switch32'?32:0;
 const sums=Object.fromEntries(['all','early','late'].map(k=>[k,names.map(accum)]));
 for(let k=1;k<=96;k++){
  const rng=random(k*715149);
  const phase=step?Math.floor(rng()*2*step):0;
  const trueP=Array.from({length:n},(_,i)=>step?Math.floor((i+phase)/step)%2?.8:.2:regime==='iid'?.5:.6);
  const Y=trueP.map(p=>Number(rng()<p));
  const P=pred(Y,trueP),cut=73+(k*37)%(n-74);
  const mutant=Y.map((y,i)=>i<cut?y:1-y);
  assert.deepEqual(P.slice(0,cut+1),pred(mutant,trueP).slice(0,cut+1));checks++;
  for(let i=0;i<n;i++){
   for(const set of ['all',...(step?[(i+phase)%step<3?'early':'late']:[])]){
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
