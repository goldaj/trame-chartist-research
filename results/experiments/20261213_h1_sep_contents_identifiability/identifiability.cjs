// node identifiability.cjs <pinned panel.json>
const p=JSON.parse(require("node:fs").readFileSync(process.argv[2],"utf8"));
const assert=require("node:assert/strict");assert(p.length===4);
const net=({risk_count:[lo,_,hi]})=>hi-lo;
const rows=p.slice(1).map((b,i)=>{
  const a=p[i],diff=k=>Math.round((b[k]-a[k])*10);
  return {at:b.announcement,x:[1,diff("pce_median_for_2021_pct"),diff("pce_median_for_2022_pct"),net(b)-net(a)],uncertainty_change:+(a.uncertainty_count.join()!==b.uncertainty_count.join())};
});
const det=a=>a.length===1?a[0][0]:a[0].reduce((r,x,j)=>r+(-1)**j*x*det(a.slice(1).map(row=>row.filter((_,k)=>k!==j))),0);
const comb=(n,k,j=0)=>k===0?[[]]:Array.from({length:Math.max(0,n-j)},(_,q)=>j+q).flatMap(i=>comb(n,k-1,i+1).map(b=>[i,...b]));
function rank(a){
 for(let k=Math.min(a.length,a[0].length);k>0;k--)if(comb(a.length,k).some(I=>comb(a[0].length,k).some(J=>det(I.map(i=>J.map(j=>a[i][j])))!==0)))return k;
 return 0;
}
const a=rows.map(r=>r.x);
const nullv=a[0].map((_,j)=>(-1)**j*det(a.map(z=>z.filter((_,k)=>k!==j))));
const augmented=a.map(x=>[1,...x]);
assert(a.every(x=>x.reduce((s,v,i)=>s+v*nullv[i],0)===0));
const replicated=a.flatMap(row=>Array.from({length:24},()=>row));
const unique=[...new Map(replicated.map(x=>[x.join(","),x])).values()];
console.log(JSON.stringify({rows,rank:rank(a),rank_plus_intercept:rank(augmented),rank_without_each:a.map((_,i)=>rank(a.filter((_,j)=>i!==j))),nullv,replicated_length:replicated.length,rank_replicated:rank(unique)},null,2));