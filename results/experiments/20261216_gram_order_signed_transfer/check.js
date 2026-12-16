function run(){
const assert=x=>{if(!x)throw Error("fixture");};
function walk(xs,mode,limit=99){
 const out=[];let begin=0;
 for(let i=3;i<xs.length&&i<=limit;i++){
  const p=xs[i-1],q=xs[i],prior=xs.slice(i-3,i);
  const a=Math.sign(p),b=Math.sign(q);
  const zero=a!==b? (a!==0&&b!==0?3:a===0?2:1):0;
  let gap=Math.abs(q-p);
  let mag=(Math.abs(p-xs[i-2])+Math.abs(xs[i-2]-xs[i-3]))/2;
  const edge=mode==="rank"?q<Math.min(...prior)||q>Math.max(...prior):gap-mag>1e-10*Math.max(1,gap,mag);
  if(edge||zero){out.push([i,i-begin,Math.sign(q-p),zero,Number(edge)]);begin=i;}
 }
 return out;
}
const ms=["rank","magnitude"],ts={cents:x=>100*x,asinh:Math.asinh,cube:x=>x**3};
const r={paths:5**6,prefix_checks:0,invariant:Object.fromEntries(ms.map(m=>[m,Object.fromEntries(Object.keys(ts).map(k=>[k,{full:0,boundaries:0}]))]))};
const values=[-3,-1,0,1,3],eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
for(let n=0;n<r.paths;n++){
 const a=Array.from({length:6},(_,i)=>values[Math.floor(n/(5**i))%5]);
 for(const m of ms){
  const base=walk(a,m);
  for(const [k,f] of Object.entries(ts)){
   const obs=walk(a.map(f),m);
   r.invariant[m][k].full+=Number(eq(obs,base));
   r.invariant[m][k].boundaries+=Number(eq(obs.map(x=>x[0]),base.map(x=>x[0])));
  }
  for(const j of [3,4,5]){
   const altered=a.map((x,i)=>i<=j?x:-x);
   assert(eq(walk(altered,m,j),base.filter(x=>x[0]<=j)));r.prefix_checks++;
  }
 }
}
const a=[-1,0,1,3,1,0],b=a.map(ts.cube);
assert(eq(walk(a,"rank"),walk(b,"rank")));
const gap=x=>Math.abs(x[3]-x[2]);
r.amplitude_collision={distance_a:gap(a),distance_b:gap(b),same_rank_tokens:true};
for(const x of Object.values(r.invariant.rank))assert(x.full===r.paths);
assert(r.invariant.magnitude.cents.full===r.paths);
return r;

}
console.log(JSON.stringify(run(),null,2));
