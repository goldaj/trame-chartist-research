function run(){
function paths(vals,n){let q=[[]];for(let j=0;j<n;j++)q=q.flatMap(p=>vals.map(v=>[...p,v]));return q;}
const jit=paths([-1,0,1],5);
const R=Object.fromEntries([0,1,3].map(x=>[x,{order:0,pairs:0,only_equal:0,min_pairs:36,max_pairs:0}]));
const ix=(q,s)=>q.reduce((j,v,i)=>s*v>s*q[j]?i:j,0);
function pairs(p,e){
 const L=p.map((v,i)=>v-(i?e:0)),U=p.map((v,i)=>v+(i?e:0)),out=[];
 for(let i=0;i<6;i++)for(let j=0;j<6;j++){
  const h=U[i],l=L[j];
  if(i===j){if(i===0&&L.every((v,k)=>v<=p[0]&&U[k]>=p[0]))out.push(0);continue;}
  if(h<=l)continue;
  if(L.every((v,k)=>k===i||k===j||Math.max(v,l+(k<j?1:0))<=Math.min(U[k],h-(k<i?1:0))))out.push(6*i+j);
 }
 return out;
}
for(const z of paths([-2,-1,0,1,2],5)){
 let p=[0];for(const d of z)p.push(p.at(-1)+d);
 const ex=new Set(jit.map(q=>{const a=p.map((v,i)=>i?v+q[i-1]:v);return 6*ix(a,1)+ix(a,-1);}));
 for(const e of [0,1,3]){
  const a=pairs(p,e);
  if(e===1&&(a.length!==ex.size||a.some(k=>!ex.has(k))))throw Error("bad joint");
  const order=new Set(a.map(k=>Math.sign((k/6|0)-(k%6))));
  const q=R[e];q.pairs+=a.length;q.min_pairs=Math.min(q.min_pairs,a.length);q.max_pairs=Math.max(q.max_pairs,a.length);
  q.order+=+(order.size===1&&!order.has(0));q.only_equal+=+(order.size===1&&order.has(0));
 }
}
return {paths:3125,explicit_perturbations_per_path:243,tolerances:R};
}
console.log(JSON.stringify(run(),null,2));
