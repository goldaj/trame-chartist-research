"use strict";
const out={words:729,cases:{}};
function paths(X){let A=[[]];for(const V of X){const B=[];for(const q of A)for(const v of V)if(!q.length||Math.abs(q.at(-1)-v)<=2)B.push([...q,v]);A=B;}return A;}
function token(p,k){for(let i=1;i<p.length;i++){const d=p[i]-p[0];if(Math.abs(d)>=k)return i+":"+Math.sign(d);}return "0:0";}
const code=x=>1<<(x+8);
function bounds(m){let lo=0,hi=17;while(!(m&(1<<lo)))lo++;while(!(m&(1<<hi)))hi--;return [lo,hi];}
function hull(m){const [lo,hi]=bounds(m);return ((1<<(hi+1))-1)^((1<<lo)-1);}
if(((code(0)|code(2))&code(1))!==0 || !(hull(code(0)|code(2))&code(1)))throw Error("fixture");
function build(A,k,left){
 const m=new Map();
 for(const p of A){
    const j=left?2:0, D=p[j+1]-p[j],e=token(p,k);
    if(!m.has(D))m.set(D,new Map());
    const q=m.get(D);
    q.set(e,(q.get(e)||0)|code(p[j]));
 }
 return m;
}
function join(A,B){
 const exact=new Set(),env=new Set(),diff=new Set();
 for(const [d,P] of A)for(const [e,p] of P)for(const [f,q] of B.get(d)??[]){
    const k=e+"|"+f;diff.add(k);
    if(p&q)exact.add(k);
    if(hull(p)&hull(q))env.add(k);
 }
 return [exact,env,diff];
}
const neq=(x,y)=>x.size!==y.size||[...x].some(v=>!y.has(v));

let st=20261215;const random=()=>((st=(Math.imul(1664525,st)+1013904223)|0)>>>0)/4294967296;
out.words=6144;
for(const alpha of [.2,.4,.6])for(let draw=0;draw<2048;draw++){
  const X=Array.from({length:6},()=>{const v=Array.from({length:13},(_,i)=>i-6).filter(()=>random()<alpha);return v.length?v:[Math.floor(random()*13)-6];});
  const F=paths(X),A=paths(X.slice(0,4)),B=paths(X.slice(2));
  for(const k of [2,3]){
   const exact=new Set(F.map(q=>token(q.slice(0,4),k)+"|"+token(q.slice(2),k))),L=build(A,k,true),R=build(B,k,false);
   const [J,H,D]=join(L,R);
   if(neq(exact,J)||[...J].some(x=>!H.has(x)||!D.has(x)))throw Error("bad join");
   const q=out.cases[alpha+"_"+k]??={compatible:0,env_wrong:0,diff_wrong:0,env_invented:0,diff_invented:0,masks:0,mask_holes:0,example:null};
   q.compatible+=F.length>0;
   q.env_wrong+=neq(H,exact);q.diff_wrong+=neq(D,exact);q.env_invented+=H.size-exact.size;q.diff_invented+=D.size-exact.size;
   for(const U of [L,R])for(const P of U.values())for(const mask of P.values()){q.masks++;q.mask_holes+=hull(mask)!==mask;}
   if(neq(H,exact))q.example??={draw,X,example:[...H].find(v=>!exact.has(v)),compatible:F.length>0};
  }
}
console.log(JSON.stringify(out,null,2));
