"use strict";
function run(){
function apply(X,k,maxv,M){
 let z=new Map(X[0].map(p=>[[p,p,0,0].join(","),[p,p,0,0]])),first=null,i0=0;
 for(let i=1;i<X.length;i++){
   const Z=new Map(),phase=new Set();
   for(const [p,a,v,n] of z.values())for(const x of X[i]){
      const cost=n+Number(Math.abs(p-x)>maxv);if(cost>M)continue;
      const s=v||((Math.abs(x-a)>=k)?Math.sign(x-a):0);
      phase.add(s);const w=[x,s?0:a,s,cost];Z.set(w.join(","),w);
   }
   z=Z;
   if(phase.size===1&&!phase.has(0)&&first===null){first=[...phase][0];i0=i;}
 }
 return [first,i0,!z.size];
}
const O={words:3125,checks:0,cases:{}};
for(let w=0;w<3125;w++){
 let u=w;const q=[0];for(let i=0;i<5;i++){const d=u%5-2;u=Math.floor(u/5);q.push(q.at(-1)+((i===1||i===3)?(d<0?-4:4):d));}
 for(const gap of [0,1]){
 const X=q.map(x=>Math.round(x/3)*3).map(x=>[x-1,x,x+1]);if(gap)X[3]=Array.from({length:17},(_,i)=>i-8);
 if(!X.every((x,j)=>x.includes(q[j])))throw Error("latent excluded");
 for(const k of [2,3]){
  const truthI=q.findIndex(x=>Math.abs(x)>=k),truth=truthI<0?null:Math.sign(q[truthI]);
  for(const [v,b] of [[2,0],[2,1],[2,2],[30,0]]){
   const [sig,when,conflict]=apply(X,k,v,b);
   const C=O.cases[[v,b,k,gap].join("_")]??={emits:0,wrong:0,conflict:0,wrong_without_conflict:0,emit_before_final:0};
   const wrong=sig!==null&&(sig!==truth||when<truthI);
   O.checks++;C.conflict+=conflict;C.emits+=(sig!==null);C.wrong+=wrong;
   C.wrong_without_conflict+=wrong&&!conflict;C.emit_before_final+=sig!==null&&when<X.length-1;
   if((v===30||b>=2)&&(wrong||conflict))throw Error("unsound budget");
  }
 }
 }
}
return O;
}
console.log(JSON.stringify(run(),null,2));