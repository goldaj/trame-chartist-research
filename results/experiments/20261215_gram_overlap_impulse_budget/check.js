"use strict";
const out={words:729,cases:{}};
function paths(X){
 let A=[{q:[],cost:0}];for(const V of X){const B=[];for(const {q,cost} of A)for(const v of V){
 const c=cost+Number(q.length>0&&Math.abs(q.at(-1)-v)>2);
 if(c<=1)B.push({q:[...q,v],cost:c});
 }A=B;}return A;
}
function token(p,k){
 for(let i=1;i<p.length;i++){const d=p[i]-p[0];if(Math.abs(d)>=k)return i+":"+Math.sign(d);}
 return "0:0";
}
function join(A,B,k){
 const map=new Map(),plain=new Set(),fixed=new Set(),double=new Set();
 for(const {q,cost} of B){const key=q.slice(0,2).join(":");if(!map.has(key))map.set(key,[]);map.get(key).push([cost,token(q,k)]);}
 for(const {q,cost} of A){const w=Number(Math.abs(q[3]-q[2])>2),t=token(q,k);for(const [c,v] of map.get(q.slice(-2).join(":"))??[]){
     const p=t+"|"+v;plain.add(p);if(cost+c-w<=1)fixed.add(p);if(cost+c<=1)double.add(p);
 }}
 return [plain,fixed,double];
}
const signs=S=>new Set([...S].map(s=>s.split("|").map(x=>x.split(":")[1]).join("|")));
const neq=(x,y)=>x.size!==y.size||[...x].some(v=>!y.has(v));
for(let w=0;w<729;w++){
 let q=w;const a=[];for(let i=0;i<6;i++){a.push(3*(q%3-1));q=Math.floor(q/3);}
 for(const gap of [0,1]){
  const X=a.map(c=>[c-1,c,c+1]);if(gap)X[2]=[-4,-3,-2,-1,0,1,2,3,4];
  const F=paths(X),A=paths(X.slice(0,4)),B=paths(X.slice(2));
  for(const k of [2,3]){
   const exact=new Set(F.map(({q})=>token(q.slice(0,4),k)+"|"+token(q.slice(2),k))),[raw,J,D]=join(A,B,k);
   if(neq(exact,J)||[...D].some(x=>!exact.has(x))||[...exact].some(x=>!raw.has(x)))throw Error("bad join");
   const q=out.cases[k+"_"+gap]??={compatible:0,no_global_but_local_join:0,independent_wrong:0,doubled_wrong:0,invented_pairs:0,lost_pairs:0,independent_sign_wrong:0,doubled_sign_wrong:0,example:null};
   q.compatible+=F.length>0;q.no_global_but_local_join+=raw.size>0&&!exact.size;
   q.independent_wrong+=neq(raw,exact);q.doubled_wrong+=neq(D,exact);
   q.invented_pairs+=raw.size-exact.size;q.lost_pairs+=exact.size-D.size;
   q.independent_sign_wrong+=neq(signs(raw),signs(exact));q.doubled_sign_wrong+=neq(signs(D),signs(exact));
   if(neq(D,exact)&&neq(raw,exact)&&exact.size)q.example??={centers:a,invented:[...raw].filter(v=>!exact.has(v)).slice(0,2),lost:[...exact].filter(v=>!D.has(v)).slice(0,2)};
  }
 }
}
console.log(JSON.stringify(out,null,2));
