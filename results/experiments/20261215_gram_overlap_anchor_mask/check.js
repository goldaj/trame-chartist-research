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
for(let w=0;w<729;w++){
 let q=w;const a=[];for(let i=0;i<6;i++){a.push(3*(q%3-1));q=Math.floor(q/3);}
 for(const c of ["dense","shared_split","adjacent_split"]){
  const special=c==="shared_split"?[2,3]:c==="adjacent_split"?[1,4]:[];
  const X=a.map((c,i)=>(special.includes(i)?[-3,-2,2,3]:[-1,0,1]).map(v=>c+v));
  const F=paths(X),A=paths(X.slice(0,4)),B=paths(X.slice(2));
  for(const k of [2,3]){
   const exact=new Set(F.map(q=>token(q.slice(0,4),k)+"|"+token(q.slice(2),k))),L=build(A,k,true),R=build(B,k,false);
   const [J,H,D]=join(L,R);
   if(neq(exact,J)||[...J].some(x=>!H.has(x)||!D.has(x)))throw Error("bad join");
   const q=out.cases[c+"_"+k]??={compatible:0,env_wrong:0,diff_wrong:0,env_invented:0,diff_invented:0,masks:0,mask_holes:0};
   q.compatible+=F.length>0;
   q.env_wrong+=neq(H,exact);q.diff_wrong+=neq(D,exact);q.env_invented+=H.size-exact.size;q.diff_invented+=D.size-exact.size;
   for(const U of [L,R])for(const P of U.values())for(const mask of P.values()){q.masks++;q.mask_holes+=hull(mask)!==mask;}
  }
 }
}
console.log(JSON.stringify(out,null,2));
