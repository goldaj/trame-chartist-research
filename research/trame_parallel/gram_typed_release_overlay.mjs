function typed(rows,asof){
 return [0,1].map(key=>{
  const x=rows.filter(([k,v,t])=>k===key&&t<=asof);
  if(!x.length)return null;
  const max=Math.max(...x.map(r=>r[2]));const v=new Set(x.filter(r=>r[2]===max).map(r=>r[1]));
  return v.size===1?[...v][0]:"?";
 });
}
function whole(rows,asof){
 const q=rows.filter(r=>r[2]<=asof).sort((a,b)=>a[2]-b[2]).at(-1);
 return [0,1].map(k=>q?.[0]===k?q[1]:null);
}
const alpha=[0,1].flatMap(k=>[-1,1].flatMap(v=>[1,2,3].map(t=>[k,v,t])));
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);const out={n:0,naive_diff:0,conflict:0,preserved_both:0,naive_order_sensitive:0};
for(const a of alpha)for(const b of alpha)for(const c of alpha){
 const arr=[a,b,c],f=typed(arr,3),n=whole(arr,3);
 for(const p of [[a,c,b],[b,a,c],[b,c,a],[c,a,b],[c,b,a]])if(!eq(typed(p,3),f))throw Error("permutation");
 if(!eq(typed([...arr,[0,-1,4],[1,1,5]],3),f))throw Error("future");
 out.n++;out.naive_diff+=!eq(f,n);out.conflict+=f.includes("?");out.preserved_both+=f.every(v=>Number.isInteger(v));out.naive_order_sensitive+=!eq(n,whole([...arr].reverse(),3));
}
console.log(JSON.stringify(out,null,2));