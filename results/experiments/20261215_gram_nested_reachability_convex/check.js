"use strict";
function paths(X){let A=[[]];for(const V of X){const B=[];for(const q of A)for(const v of V)if(!q.length||Math.abs(q.at(-1)-v)<=2)B.push([...q,v]);A=B;}return A;}
function event(p,k){for(let i=2;i<p.length;i++){let d=p[i]-p[1];if(Math.abs(d)>=k)return [i+1,Math.sign(d)];}return [0,0];}
const key=(k,s,l)=>[k,...s,...l].join(":");
function feasible(X,k,s,l,mode){
 let V=new Map();
 for(const x of X[0])for(const a of X[1])if(Math.abs(a-x)<=2&&2+Math.abs(a-x)===k) V.set(a+":"+a,[a,a]);
 const ours=(d,t,h,[u,v])=>!u||t<u?Math.abs(d)<h:t>u?true:Math.abs(d)>=h&&Math.sign(d)===v;
 for(let j=2;j<X.length;j++){
    const N=new Map();
    for(const [a,p] of V.values())for(const x of X[j]){
       if(Math.abs(x-p)>2)continue;
       if(ours(x-a,j+1,k,s)&&ours(x-a,j+1,k+2,l))N.set(a+":"+x,[a,x]);
    }
    V=N;
    if(mode){
      const U=new Map();
      for(const [a,x] of V.values()){const q=U.get(a)??[Infinity,-Infinity];q[0]=Math.min(q[0],x);q[1]=Math.max(q[1],x);U.set(a,q);}
      for(const [a,[l0,r0]] of U)for(let x=l0;x<=r0;x++)if(mode===1||(X[j].includes(x)&&ours(x-a,j+1,k,s)&&ours(x-a,j+1,k+2,l)))V.set(a+":"+x,[a,x]);
    }
 }
 return V.size>0;
}
const O={words:3072,cases:{}};
let st=20261215;const random=()=>((st=(Math.imul(1664525,st)+1013904223)|0)>>>0)/4294967296;
for(const alpha of [.35,.65])for(let w=0;w<1536;w++){
   const X=Array.from({length:6},()=>{const v=Array.from({length:13},(_,i)=>i-6).filter(()=>random()<alpha);return v.length?v:[Math.floor(random()*13)-6];});
   const p=paths(X),T=new Set(),A={};
   for(const v of p){
      const k=2+Math.abs(v[1]-v[0]),s=event(v,k),l=event(v,k+2);
      const q=A[k]??=[new Map(),new Map()];
      q[0].set(s.join(),s);q[1].set(l.join(),l);T.add(key(k,s,l));
   }
   const truth=new Set(),q=O.cases[alpha]??={compatible:0,candidates:0,exact:0,hull_pairs:0,masked_pairs:0,hull_cases:0,masked_cases:0,example:null};
   let h=false,m=false;
   for(const [ks,[P,Q]] of Object.entries(A)){
     const k=+ks;
     for(const s of P.values())for(const l of Q.values()){
       if(l[0]&&(!s[0]||l[0]<=s[0]))continue;
       if(l[0]&&l[1]!==s[1]&&l[0]-s[0]<Math.ceil((2*k+2)/2))continue;
       const v=key(k,s,l),a=feasible(X,k,s,l,0),b=feasible(X,k,s,l,1),c=feasible(X,k,s,l,2);
       q.candidates++;
       if(a)truth.add(v);
       if(a&&(!b||!c))throw Error("approximation discarded truth");
       if(b&&!a){h=true;q.hull_pairs++;}
       if(c&&!a){m=true;q.masked_pairs++;q.example??={w,X,k,s,l};}
     }
   }
   if(T.size!==truth.size||[...T].some(v=>!truth.has(v)))throw Error("exact mismatch");
   q.compatible+=p.length>0;q.exact+=truth.size;q.hull_cases+=h;q.masked_cases+=m;
}
console.log(JSON.stringify(O,null,2));
