function run(){
const assert=x=>{if(!x)throw Error("fixture");};
function walk(x,mode,limit=99){
 const scale=x.map((_,j)=>j>0&&x[j-1]<0?1:3);
 const shape=x.map((a,j)=>Math.asinh(a/scale[j]));
 const out=[];
 for(let i=3;i<x.length&&i<=limit;i++){
  const k=scale[i],p=x.slice(i-3,i+1);
  const a=mode==="mixed"?shape.slice(i-3,i+1):mode==="rescored"?p.map(z=>Math.asinh(z/k)):mode==="fixed"?p.map(z=>Math.asinh(z/3)):p;
  const last=a[3],history=a.slice(0,3);
  const side=last>Math.max(...history)?1:last<Math.min(...history)?-1:0;
  let zero=0;if(Math.sign(x[i])!==Math.sign(x[i-1]))zero=x[i]===0?1:x[i-1]===0?2:3;
  if(side||zero)out.push([i,side,zero]);
 }
 return out;
}
const count={paths:5**6,prefix_checks:0,total:{},strictly_positive:{},no_zero_level_or_crossing:{}};
function audit(k,a,b){
 const s=count[k];s.n=(s.n??0)+1;
 const ai=new Set(a.map(x=>x[0])),bi=new Set(b.map(x=>x[0]));
 for(const [key,flag] of Object.entries({
  changed_token:JSON.stringify(a)!==JSON.stringify(b),
  boundary_inserted:b.some(x=>!ai.has(x[0])),
  boundary_missing:a.some(x=>!bi.has(x[0])),
  wrong_side:b.some(x=>a.some(y=>x[0]===y[0]&&x[1]!==y[1]))
 }))s[key]=(s[key]??0)+Number(flag);
}
const p=[-3,-1,0,1,3];
let witness=null;
for(let n=0;n<count.paths;n++){
 const a=Array.from({length:6},(_,i)=>p[Math.floor(n/5**i)%5]);
 const r=walk(a,"raw"),m=walk(a,"mixed");
 for(const op of ["rescored","fixed"])assert(JSON.stringify(walk(a,op))===JSON.stringify(r));
 audit("total",r,m);
 if(a.every(x=>x>0))audit("strictly_positive",r,m);
 if(a.every(x=>x<0)||a.every(x=>x>0)){
  audit("no_zero_level_or_crossing",r,m);
  if(witness===null&&JSON.stringify(r)!==JSON.stringify(m))witness={path:a,raw:r,mixed:m};
 }
 for(const i of [3,4,5]){
  const altered=a.map((x,j)=>j>i?-x:x);
  for(const op of ["raw","mixed","rescored"])assert(JSON.stringify(walk(a,op,i))===JSON.stringify(walk(altered,op,i)));
  count.prefix_checks+=3;
 }
}
return {...count,witness};

}
console.log(JSON.stringify(run(),null,2));
