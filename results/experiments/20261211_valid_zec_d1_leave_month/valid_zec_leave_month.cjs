// node valid_zec_leave_month.cjs path/to/metrics.json
const m=JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8'));
const keys=['braid','ema50_200_d1','persistence_d1'], months=Object.keys(m.scores.braid.months).sort();
const n0=m.scores.braid.months[months[0]].n;
if(m.scores.braid.months[months[0]].ba!==null) throw Error('expected single-class first block');
const R=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i), eq=(a,b)=>Math.abs(a-b)<1e-10;
const paired=months.slice(1).map(h=>{
 const n=m.scores.braid.months[h].n;
 return R(1,n-1).flatMap(p=>{
  const q=n-p;
  const b=keys.map(k=>R(0,p).flatMap(a=>R(0,q).filter(b=>eq((a/p+b/q)/2,m.scores[k].months[h].ba)).map(b=>[a,b])));
  return b[0].flatMap(a=>b[1].flatMap(c=>b[2].map(d=>({p,q,s:[a,c,d]}))));
 });
});
let n=0,out=Object.fromEntries(months.map(k=>[k,{ema:[Infinity,-Infinity],pers:[Infinity,-Infinity]}]));
const add=(xs,field)=>xs.reduce((a,x)=>a+x[field],0);
const ba=(xs,k)=>(xs.reduce((a,x)=>a+x.s[k][0],0)/add(xs,'p')+xs.reduce((a,x)=>a+x.s[k][1],0)/add(xs,'q'))/2;
for(const a of paired[0]) for(const b of paired[1]) for(const c of paired[2]) for(const j of [0,1]){
 const l=[a,b,c],p=add(l,'p')+n0*j,q=m.n-p;
 const s=keys.map((k,i)=>{
  const [u,v]=[0,1].map(r=>l.reduce((w,x)=>w+x.s[i][r],0));
  return (2*m.scores[k].ba-u/p-v/q)*(j?p:q);
 });
 if(!s.every(x=>x>=-1e-8&&x<n0+1e-8&&Math.abs(Math.round(x)-x)<1e-8)) continue;
 n++;
 const xs=[{p:j*n0,q:(1-j)*n0,s:s.map(x=>j?[Math.round(x),0]:[0,Math.round(x)])},...l];
 for(const i of months.keys()){
  const z=xs.filter((_,k)=>k!==i);
  for(const [f,k] of [['ema',1],['pers',2]]){
   const d=(ba(z,0)-ba(z,k))*100;
   out[months[i]][f]=[Math.min(out[months[i]][f][0],d),Math.max(out[months[i]][f][1],d)];
  }
 }
}
if(!n) throw Error('no compatible aggregates');
console.log(JSON.stringify({n,out},null,2));
