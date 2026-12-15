"use strict";
function paths(X){let A=[[]];for(const V of X){const B=[];for(const q of A)for(const v of V)if(!q.length||Math.abs(q.at(-1)-v)<=2)B.push([...q,v]);A=B;}return A;}
function event(p,k){for(let i=2;i<p.length;i++){let d=p[i]-p[1];if(Math.abs(d)>=k)return [i+1,Math.sign(d)];}return [0,0];}
const key=(k,s,l)=>[k,...s,...l].join(":");
const O={words:729,cases:{}};
for(let w=0;w<729;w++){
 let q=w;const a=[];for(let i=0;i<6;i++){a.push(3*(q%3-1));q=Math.floor(q/3);}
 for(const gap of [0,2,4]){
   const X=a.map(c=>[c-1,c,c+1]);if(gap)X[gap-1]=[-4,-3,-2,-1,0,1,2,3,4];
   const p=paths(X),T=new Set(),A={};
   for(const v of p){
      const k=2+Math.abs(v[1]-v[0]),s=event(v,k),l=event(v,k+2);
      const q=A[k]??=[new Map(),new Map()];
      q[0].set(s.join(),s);q[1].set(l.join(),l);T.add(key(k,s,l));
   }
   const M=new Set(),N=new Set(),E=new Set();
   for(const [ks,[P,Q]] of Object.entries(A)){
     const k=+ks;
     for(const s of P.values())for(const l of Q.values()){
       const v=key(k,s,l);M.add(v);
       if(l[0]&&(!s[0]||l[0]<s[0]))continue;
       N.add(v);
       if(l[0]&&l[1]!==s[1]&&l[0]-s[0]<Math.ceil((2*k+2)/2))continue;
       E.add(v);
     }
   }
   if([...T].some(v=>!E.has(v)))throw Error("necessary condition removed valid");
   const q=O.cases[gap]??={compatible:0,wrong_plain:0,wrong_order:0,wrong_distance:0,pairs_plain:0,pairs_order:0,pairs_distance:0,truth:0,example:null};
   q.compatible+=p.length>0;
   q.wrong_plain+=M.size>T.size;q.wrong_order+=N.size>T.size;q.wrong_distance+=E.size>T.size;
   q.pairs_plain+=M.size-T.size;q.pairs_order+=N.size-T.size;q.pairs_distance+=E.size-T.size;q.truth+=T.size;
   if(E.size>T.size)q.example??={a,extra:[...E].find(v=>!T.has(v))};
 }
}
console.log(JSON.stringify(O,null,2));
