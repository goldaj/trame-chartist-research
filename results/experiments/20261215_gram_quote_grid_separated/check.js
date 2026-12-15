"use strict";
const out={queries:0,words:729,cases:{}};
function parse(Z,k,s,sign) {
 let states=new Map(Z[0].map(x=>[x,[new Set([x]),new Set()]]));
 const result=[new Set(["open"])];
 for(let t=1;t<Z.length;t++) {
  const N=new Map();
  for(const x of Z[t]) {
   const A=new Set(),E=new Set();
   for(const [prev,[a,e]] of states) {
    if(Math.abs(x-prev)>s)continue;
    for(const z of e)E.add(z);
    for(const z of a) {
     const d=x-z;if(Math.abs(d)<k)A.add(z);
     else E.add(sign?String(Math.sign(d)):t+":"+Math.sign(d));
    }
   }
   if(A.size||E.size)N.set(x,[A,E]);
  }
  states=N;const r=new Set();
  for(const [a,e] of states.values()) {if(a.size)r.add("open"); for(const z of e)r.add(z);}
  result.push(r);
 }
 return result;
}
const eq=(a,b)=>a.size===b.size&&[...a].every(x=>b.has(x));
const cert=S=>S.size===1&&!S.has("open")?[...S][0]:null;
for(let w=0;w<729;w++) {
 let u=w;const q=[];for(let i=0;i<6;i++){q.push(3*(u%3-1));u=Math.floor(u/3);}
 for(const gap of [0,1]) {
 const Z=q.map(x=>[x-1,x,x+1]);if(gap)Z[2]=[-4,-3,-2,-1,0,1,2,3,4];
 for(const s of [1,2,3])for(const k of [2,3]) {
   const S=parse(Z,k,s,true),A=parse(Z,k,s,false);
   const p=S.findIndex(x=>cert(x)!==null),a=A.findIndex(x=>cert(x)!==null);
   const e=S.findIndex(x=>x.has("open")&&x.size===2);
   const key=s+"_"+k+"_"+gap;
   const C=out.cases[key]??={viable:0,early_viable:0,earlier_than_date_viable:0,early_sign:0,early_date_sign:0,any_sign:0,premature:0,premature_later_opposite:0,example:null};
   for(let i=0;i<6;i++){
      out.queries++;
      const projected=new Set([...A[i]].map(x=>x==="open"?x:x.split(":")[1]));
      if(!eq(projected,S[i]))throw Error("projection");
      if(p>=0&&i>=p&&S[i].size&&cert(S[i])!==cert(S[p]))throw Error("changed certified past");
   }
   if(S.at(-1).size){
      C.viable++;
      if(p>=0&&p<5){C.early_viable++;if(a<0||p<a)C.earlier_than_date_viable++;}
   }
   if(p>=0)C.any_sign++;
   if(p>=0&&p<5){C.early_sign++; if(a<0)C.example??={q,prefix:p+1,sign:cert(S[p]),date_candidates:[...A[p]].sort()};}
   if(a>=0&&a<5)C.early_date_sign++;
   if(e>=0&&e<5){
    C.premature++;
    const z=[...S[e]].find(x=>x!=="open");
    if(S.slice(e+1).some(x=>x.has(String(-Number(z)))))C.premature_later_opposite++;
   }
 }
 }
}
const ex=[[0],[1,2],[2,3]];
if(!eq(parse(ex,2,2,true).at(-1),new Set(["1"]))||!eq(parse(ex,2,2,false).at(-1),new Set(["1:1","2:1"])))throw Error("fixture");
console.log(JSON.stringify(out,null,2));
