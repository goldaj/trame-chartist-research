"use strict";
const out={words:729,cases:{}};
function paths(X){
 let A=[[]];for(const V of X){const B=[];for(const q of A)for(const v of V)if(!q.length||Math.abs(q.at(-1)-v)<=2)B.push([...q,v]);A=B;}
 return A;
}
function token(p,k){
 for(let i=1;i<p.length;i++){const d=p[i]-p[0];if(Math.abs(d)>=k)return i+":"+Math.sign(d);}
 return "0:0";
}
function join(A,B,key,k){
 const b=new Map(),res=new Set();
 for(const p of B){const q=key(p,false);if(!b.has(q))b.set(q,new Set());b.get(q).add(token(p,k));}
 for(const p of A)for(const v of b.get(key(p,true))??[])res.add(token(p,k)+"|"+v);
 return res;
}
const ext=(p,l)=>l?p.slice(-2).join(":"):p.slice(0,2).join(":");
const endpoint=(p,l)=>l?p[3]:p[1];
const signs=S=>new Set([...S].map(s=>s.split("|").map(x=>x.split(":")[1]).join("|")));
for(let w=0;w<729;w++){
 let q=w;const a=[];for(let i=0;i<6;i++){a.push(3*(q%3-1));q=Math.floor(q/3);}
 for(const gap of [0,1]){
  const X=a.map(c=>[c-1,c,c+1]);if(gap)X[2]=[-4,-3,-2,-1,0,1,2,3,4];
  const F=paths(X),A=paths(X.slice(0,4)),B=paths(X.slice(2));
  for(const k of [2,3]){
   const exact=new Set(F.map(q=>token(q.slice(0,4),k)+"|"+token(q.slice(2),k))),J=join(A,B,ext,k);
   const one=join(A,B,endpoint,k),raw=join(A,B,()=>0,k);
   const neq=(x,y)=>x.size!==y.size||[...x].some(v=>!y.has(v));
   if(neq(exact,J)||[...J].some(x=>!one.has(x)||!raw.has(x)))throw Error("bad join");
   const q=out.cases[k+"_"+gap]??={compatible:0,locally_valid_globally_impossible:0,raw_wrong:0,point4_wrong:0,raw_invented_pairs:0,point4_invented_pairs:0,raw_sign_wrong:0,point4_sign_wrong:0,example:null};
   q.compatible+=F.length>0;
   q.locally_valid_globally_impossible+=!!A.length&&!!B.length&&!F.length;
   q.raw_wrong+=neq(raw,exact);q.point4_wrong+=neq(one,exact);
   q.raw_invented_pairs+=raw.size-exact.size;q.point4_invented_pairs+=one.size-exact.size;
   q.raw_sign_wrong+=neq(signs(raw),signs(exact));q.point4_sign_wrong+=neq(signs(one),signs(exact));
   if(neq(one,exact)&&exact.size)q.example??={centers:a,extra:[...one].filter(v=>!exact.has(v)),truth:[...exact]};
  }
 }
}
console.log(JSON.stringify(out,null,2));
