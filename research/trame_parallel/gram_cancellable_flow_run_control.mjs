const assert=(x)=>{if(!x)throw Error("fixture")};
function state(x){
 let t=0,y=[0,0];
 for(const a of x){t=a?t+a:t-Math.sign(t);if(Math.abs(t)===2){y[t>0?1:0]++;t=0;}}
 return y;
}
function prec(x){
 const r=[];const q=Array(9).fill(0);
 for(let i=0;i<x.length;i++){
   const a=x[i], k=r.length-1;
   if(k>=0&&r[k][0]===a)r[k][1]++;else r.push([a,1]);
   if(i)q[(x[i-1]+1)*3+a+1]++;
 }
 const a=r.map(e=>e.join(":")).sort().join("|");let y=[0,0];
 for(const [sign,n] of r)if(sign)y[sign>0?1:0]+=Math.floor(n/2);
 return [a,a+"#"+q.join(","),y];
}
function explore(reversed){
 const maps=[new Map(),new Map()];let n=0,c=0;const eg=[null,null];
 for(let j=0;j<6561;j++){
  const i=reversed?6560-j:j;let k=i,x=[];
  for(let l=0;l<8;l++){x.push(k%3-1);k=Math.floor(k/3);}
  const y=state(x),sr=state(x.map(v=>-v));assert(y[0]===sr[1]&&y[1]===sr[0]);
  const [a,b,p]=prec(x);if(String(p)!==String(y))c++;
  for(const [h,m] of [a,b].entries()){
   const d=maps[h];if(!d.has(m))d.set(m,new Map());
   if(!d.get(m).has(String(y)))d.get(m).set(String(y),i);
  }
  n++;
 }
 const decode=(i)=>{let x=[];for(let l=0;l<8;l++){x.push(i%3-1);i=Math.floor(i/3);}return {word:x,closure:state(x)};};
 return {n,different_from_unpaired_runs:c,controls:maps.map(d=>{let best=null,v=0;for(const e of d.values())if(e.size>1){v++;let both=Array.from(e.values()).sort((a,b)=>a-b).slice(0,2);if(!best||both[0]<best[0]||both[0]===best[0]&&both[1]<best[1])best=both;}return {classes:d.size,split:v,example:best?.map(decode)??null}})};
}
const a=explore(false),b=explore(true);
for(const [i,t] of a.controls.entries()){assert(t.classes===b.controls[i].classes&&t.split===b.controls[i].split);}
assert(a.n===b.n&&a.different_from_unpaired_runs===b.different_from_unpaired_runs);
console.log(JSON.stringify(a,null,2));