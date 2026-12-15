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

out.words=3125;
for(let w=0;w<3125;w++){
 let u=w;const q=[0];for(let i=0;i<5;i++){q.push(q.at(-1)+(u%5-2));u=Math.floor(u/5);}
 for(const gap of [0,1]){
  const X=q.map(x=>Math.round(x/3)*3).map(x=>[x-1,x,x+1]);if(gap)X[3]=Array.from({length:13},(_,i)=>i-6);
  if(!X.every((x,j)=>x.includes(q[j])))throw Error("latent excluded");
  for(const s of [1,2,3,30])for(const k of [2,3]){
    const R=parse(X,k,s,true),i=R.findIndex(x=>cert(x)!==null);
    const first=q.findIndex(x=>Math.abs(x)>=k),truth=first<0?null:String(Math.sign(q[first]));
    const conflict=!R.at(-1).size;out.queries++;
    if(s>=2&&conflict)throw Error("sound bound conflict");
    const a=out.cases[s+"_"+k+"_"+gap]??={emit:0,conflict:0,emit_then_conflict:0,wrong:0,wrong_no_conflict:0,emit_before_truth:0};
    a.conflict+=conflict;
    if(i<0)continue;
    a.emit++;
    a.emit_then_conflict+=conflict;
    const inferred=cert(R[i]),wrong=inferred!==truth||i<first;
    a.wrong+=wrong;a.wrong_no_conflict+=wrong&&!conflict;a.emit_before_truth+=first>=0&&i<first;
    if(s>=2&&wrong)throw Error("unsound certificate");
  }
 }
}
console.log(JSON.stringify(out,null,2));
