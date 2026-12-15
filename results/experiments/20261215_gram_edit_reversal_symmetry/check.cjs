const assert = require("node:assert/strict");
const alpha="UDF", N=8, J=x=>[...x].reverse().map(c=>c==="U"?"D":c==="D"?"U":"F").join("");
function ed(a,b){
  let x=Array.from({length:b.length+1},(_,i)=>i);
  for(let i=0;i<a.length;i++){
    const y=[i+1];
    for(let j=0;j<b.length;j++) y.push(Math.min(y[j]+1,x[j+1]+1,x[j]+(a[i]!==b[j])));
    x=y;
  }
  return x[b.length];
}
const label=x=>x>0?"A":x<0?"B":"tie";
function test(T,exact){
 const gap=w=>ed(w,T[1])-ed(w,T[0]);
 const p=new Map(),W=[];
 function visit(w){
  let z=new Set();
  if(w.length===N){W.push(w);z.add(label(gap(w)));}
  else for(const c of alpha)for(const e of visit(w+c))z.add(e);
  p.set(w,z);return z;
 }
 visit("");
 const cert=w=>Array.from({length:N},(_,i)=>i+1).find(k=>p.get(w.slice(0,k)).size===1);
 const r={T,final:{A:0,B:0,tie:0},early:{A:0,B:0,tie:0},swaps:0,self:0,age_diff_words:0,delta_max:0,example:null};
 for(const w of W){
  const v=J(w), g=gap(w), h=gap(v), c=cert(w),d=cert(v);
  assert.equal(w,J(v)); if(exact)assert.equal(g,-h||0);
  r.swaps+=Number(g===(-h||0));r.self+=Number(w===v);
  r.final[label(g)]++;if(c<N)r.early[label(g)]++;
  if(c!==d){r.age_diff_words++;r.delta_max=Math.max(r.delta_max,Math.abs(c-d)); if(!r.example&&g!==0)r.example={w,v,c,d};}
 }
 if(exact)assert.equal(r.final.A,r.final.B);
 return r;
}
console.log(JSON.stringify({base:test(["UUDDUUDD","UDUUDDUD"],false),sym:test(["UUDDDUUD",J("UUDDDUUD")],true)},null,2));
