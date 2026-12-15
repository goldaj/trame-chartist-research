"use strict";
function paths(X){let A=[[]];for(const V of X){const B=[];for(const q of A)for(const v of V)if(!q.length||Math.abs(q.at(-1)-v)<=2)B.push([...q,v]);A=B;}return A;}
function event(p,k){for(let i=2;i<p.length;i++){let d=p[i]-p[1];if(Math.abs(d)>=k)return [i+1,Math.sign(d)];}return [0,0];}
const key=(k,s,l)=>[k,...s,...l].join(":");

function feasible(X,k,s,l){
 let V=new Map();
 for(const x of X[0])for(const a of X[1])if(Math.abs(a-x)<=2&&2+Math.abs(a-x)===k) V.set(a+":"+a,[a,a]);
 let checks=0;
 const ours=(d,t,h,[u,v])=>!u||t<u?Math.abs(d)<h:t>u?true:Math.abs(d)>=h&&Math.sign(d)===v;
 for(let j=2;j<X.length;j++){
    const N=new Map();
    for(const [a,p] of V.values())for(const x of X[j]){
       checks++;if(Math.abs(x-p)>2)continue;
       if(ours(x-a,j+1,k,s)&&ours(x-a,j+1,k+2,l))N.set(a+":"+x,[a,x]);
    }
    V=N;
 }
 return [V.size>0,checks];
}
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
   const E=new Set(),F=new Set(),truth=new Set();let checks=0;
   for(const [ks,[P,Q]] of Object.entries(A)){
     const k=+ks;
     for(const s of P.values())for(const l of Q.values()){
       const v=key(k,s,l);
       if(l[0]&&(!s[0]||l[0]<s[0]))continue;
       if(l[0]&&l[1]!==s[1]&&l[0]-s[0]<Math.ceil((2*k+2)/2))continue;
       E.add(v);
       if(l[0]&&l[0]<=s[0])continue;
       F.add(v);
       const [ok,z]=feasible(X,k,s,l);checks+=z;
       if(ok)truth.add(v);
     }
   }
   if(T.size!==truth.size||[...T].some(v=>!truth.has(v)||!F.has(v)))throw Error("disagrees with enumeration");
   const q=O.cases[gap]??={compatible:0,wrong_distance:0,wrong_strict:0,extra_distance:0,extra_strict:0,true_pairs:0,checks:0};
   q.compatible+=p.length>0;
   q.wrong_distance+=E.size>T.size;q.wrong_strict+=F.size>T.size;
   q.extra_distance+=E.size-T.size;q.extra_strict+=F.size-T.size;q.true_pairs+=T.size;q.checks+=checks;
 }
}
console.log(JSON.stringify(O,null,2));
