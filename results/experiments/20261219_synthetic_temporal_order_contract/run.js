// Synthetic fixture only, no input files or market data. Run with Node.js.
function rng(seed) {
 let a=seed>>>0;
 return function(){
  a=(a+0x6D2B79F5)>>>0;
  let t=Math.imul(a^(a>>>15),1|a);
  t^=t+Math.imul(t^(t>>>7),61|t);
  return ((t^(t>>>14))>>>0)/4294967296;
 };
}
function shape(r) {
 const p=[0];
 for(const d of r)p.push(p[p.length-1]+d);
 return p;
}
function order(r) {
 const p=shape(r),max=Math.max(...p.map(Math.abs));
 return Number(p.findIndex(x=>Math.abs(x)===max)<12);
}
function invariant(r) {
 const p=shape(r);
 return JSON.stringify([p.at(-1),r.slice().sort((x,y)=>x-y),r.reduce((x,y)=>x+Math.abs(y),0),
   Math.max(...p)-Math.min(...p),p.reduce((x,y)=>x+Math.abs(y),0)]);
}
function shuffled(r,g){
 const s=r.slice();
 for(let i=s.length-1;i>0;i--){const j=Math.floor(g()*(i+1));[s[i],s[j]]=[s[j],s[i]];}
 return s;
}
function run(){
 const g=rng(1926),early=[1,2,-1,-3,1,...Array(19).fill(0)],late=early.slice().reverse();
 const rows=[];
 for(let i=0;i<16384;i++){
  const bit=Number(g()<0.5),p=bit?early:late;
  const signal=g()<0.65?bit:1-bit,none=Number(g()<0.5);
  rows.push({bit,signal,none,static:invariant(p),order:order(p),perm:order(shuffled(p,g))});
 }
 const exact=rows.reduce((n,r)=>n+Number(r.bit===r.order),0);
 const unique=new Set(rows.map(r=>r.static)).size;
 const scores={};
 for(const label of ["signal","none"]){
  const res={};
  for(const key of ["static","order","perm"]){
   const counts=new Map();
   for(const r of rows.slice(0,8192)){
    const c=counts.get(r[key])??[0,0];c[r[label]]++;counts.set(r[key],c);
   }
   const n=[0,0],correct=[0,0];
   for(const r of rows.slice(8192)){
    const c=counts.get(r[key])??[0,0];
    const y=r[label],pred=Number(c[1]>c[0]);
    n[y]++;correct[y]+=Number(y===pred);
   }
   const ba=0.5*(correct[0]/n[0]+correct[1]/n[1]);
   const lower=ba-Math.sqrt(Math.log(20)*(1/n[0]+1/n[1])/8);
   res[key]={n,correct,ba,lower};
  }
  scores[label]=res;
 }
 const pass=unique===1&&exact===rows.length&&scores.signal.order.lower>0.60
   &&Object.values(scores.none).every(m=>Math.abs(m.ba-0.5)<=0.02);
 return {n:rows.length,unique_static_tokens:unique,order_decoded:exact,pass,scores};
}
console.log(JSON.stringify(run(),null,2));
