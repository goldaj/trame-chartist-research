"use strict";
const W=[];for(let u=0;u<8;u++)for(let d=0;d<6;d++)W.push([u,d]);
const obs=(u,d,t)=>u+d<=t?[Math.floor(u/2)*2,u+d]:null;
const proto=(O,t,k)=>Array.from({length:8},(_,u)=>u).filter(u=>O?u>=O[0]&&u<=O[0]+1&&u>=O[1]-k&&u<=O[1]:u+k>t);
const order=(A,B)=>new Set(A.flatMap(a=>B.map(b=>Math.sign(b-a))));
const modes=["d3","d3wait","d5","buckets"],R={};for(const z of modes)R[z]={definite:0,wrong:0,wrong_worlds:0,wrong_silent:0,silent_worlds:0,before_both:0,conflict:0,example:null};
for(const [a,da] of W)for(const [b,db] of W){
 const T=Math.sign(b-a),C0=obs(a,da,12),D0=obs(b,db,12);
 const silent=order(proto(C0,12,3),proto(D0,12,3)).size>0;
 const err=new Set(),hurts=new Set();
 for(let t=0;t<=12;t++){
   const A=obs(a,da,t),B=obs(b,db,t);
   for(const z of modes){
     const u=R[z];
     if(z==="buckets"){
       if(!(A&&B)||A[0]===B[0])continue;
       u.definite++;if(Math.sign(B[0]-A[0])!==T)throw Error("bad bucket");
       continue;
     }
     if(z==="d3wait"&&!(A&&B))continue;
     const k=z==="d5"?5:3,p=proto(A,t,k),q=proto(B,t,k),v=order(p,q);
     if(!v.size){u.conflict++;if(k===5)throw Error("conflict under valid bound");continue;}
     if(v.size!==1)continue;
     u.definite++;u.before_both+=!(A&&B);
     if(!v.has(T)){
       if(k===5)throw Error("wrong under valid bound");
       u.wrong++;err.add(z);if(silent){u.wrong_silent++;hurts.add(z);}
       if(silent&&!u.example)u.example={a,da,b,db,t,obsA:A,obsB:B,possibleA:p,possibleB:q,emitted:[...v][0]};
     }
   }
 }
 for(const z of err)R[z].wrong_worlds++;
 for(const z of hurts)R[z].silent_worlds++;
}
console.log(JSON.stringify({worlds:W.length**2,prefixes:W.length**2*13,methods:R},null,2));
