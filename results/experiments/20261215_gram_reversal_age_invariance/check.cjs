function run(){
let P=[[]];for(let i=0;i<6;i++)P=P.flatMap(p=>[-2,-1,0,1,2].map(x=>[...p,x]));
function f(p){
 const l=p.flatMap((v,i)=>v?[[Math.sign(v),i]]:[]),tot=p.reduce((s,x)=>s+Math.abs(x),0);
 if(!l.length)return [0,1,1,1];
 const q=l.slice(1).filter(([a],i)=>a!==l[i][0]);
 if(!q.length)return [0,1,1,1];
 const k=q.at(-1)[1];
 return [q.length/(l.length-1),(p.length-1-k)/(p.length-1),
   p.slice(k).reduce((s,x)=>s+Math.abs(x),0)/tot,
   p.slice(k+1).reduce((s,x)=>s+Math.abs(x),0)/tot];
}
const R=Object.fromEntries(["transition_density","time_age","run_mass_inclusive","run_mass_after_pivot"].map(k=>[k,{subdivision_stable:0,zero_insertion_stable:0,excursion_changes:0}]));
let changed=0;
for(const p of P){
 const s=p.flatMap(q=>Math.abs(q)===2?[Math.sign(q),Math.sign(q)]:[q]);
 const z=p.flatMap(q=>[q,0]);const k=p.findIndex(x=>x!==0);
 const e=k<0?p:[...p.slice(0,k),p[k]+Math.sign(p[k])*3,-Math.sign(p[k])*3,...p.slice(k+1)];
 const [a,b,c,d]=[p,s,z,e].map(f);
 changed+=+(s.length!==p.length);
 for(const [i,r] of Object.values(R).entries()){r.subdivision_stable+=+(a[i]===b[i]);r.zero_insertion_stable+=+(a[i]===c[i]);r.excursion_changes+=+(a[i]!==d[i]);}
}
if(R.run_mass_inclusive.subdivision_stable!==P.length)throw Error("broken");
return {total:P.length,changed,R};
}
console.log(JSON.stringify(run(),null,2));
