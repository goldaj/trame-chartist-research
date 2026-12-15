function run(){
const idx=(p,s)=>p.reduce((j,v,i)=>s*v>s*p[j]?i:j,0);
function paths(vals,n){let q=[[]];for(let j=0;j<n;j++)q=q.flatMap(p=>vals.map(v=>[...p,v]));return q;}
const jit=paths([-1,0,1],5);
const R=Object.fromEntries(["high","low","pair"].map(x=>[x,{actual:0,certified:0,strict:0,strict_missed:0}]));
for(const z of paths([-2,-1,0,1,2],5)){
 const p=[0];for(const d of z)p.push(p.at(-1)+d);
 const j=[idx(p,1),idx(p,-1)];
 const actual=j.map(()=>true);
 for(const d of jit){let q=p.map((v,i)=>i?v+d[i-1]:v);
 actual[0]&&=j[0]===idx(q,1);actual[1]&&=j[1]===idx(q,-1);}
 const relate=(h,s,strict)=>p.every((v,i)=>{if(i===h)return true;
 const upper=s*v+ +(i!==0),lower=s*p[h]- +(h!==0);
 return strict||i<h?upper<lower:upper<=lower;});
 const cert=j.map((h,k)=>relate(h,k?-1:1,false));
 const strict=j.map((h,k)=>relate(h,k?-1:1,true));
 for(const [k,i] of [["high",0],["low",1],["pair",2]]){
 const eq=node=>i===2?node.every(Boolean):node[i], a=eq(actual), c=eq(cert),s=eq(strict);
 if(a!==c||(s&&!a))throw Error("broken certificate");
 R[k].actual+=+a;R[k].certified+=+c;R[k].strict+=+s;R[k].strict_missed+=+(a&&!s);
 }
}
return {paths:3125, perturbations_per_path:243, results:R};
}
console.log(JSON.stringify(run(),null,2));
