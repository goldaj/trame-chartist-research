// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const pairs=[[0,1],[0,2],[1,2]];
const classify=(set)=>set.size===1?[...set][0]:null;
const s={fixtures:0,configurations:0,certified_pairs:0,certified_all_pairs:0,exact_total_vs_adjacent_checks:0,no_absolute_sign_certified:0,no_absolute_but_relative_certified:0,any_clock_ambiguity:0};let witness=null;
for(let i=0;i<125;i++){
 let n=i;const r=Array.from({length:3},()=>{const x=n%5-2;n=Math.floor(n/5);return x;});
 for(let j=0;j<8;j++){
  const w=[0,1,2].map(k=>(j>>k)&1),p=pairs.map(()=>new Set()),a=w.map(()=>new Set());
  function visit(k,v){
   if(k===3){
    for(let g=-2;g<=2;g++){
      v.forEach((x,i)=>a[i].add(Math.sign(x+g)));
      pairs.forEach(([i,j],k)=>p[k].add(Math.sign((v[i]+g)-(v[j]+g))));
      s.configurations++;
    }
    return;
   }
   for(let z=-w[k];z<=w[k];z++)visit(k+1,[...v,r[k]+z]);
  }
  visit(0,[]);s.fixtures++;
  const abs=a.map(classify),certain=p.map(classify).map(x=>x===0?null:x);
  const formula=pairs.map(([u,v])=>Math.abs(r[u]-r[v])>w[u]+w[v]?Math.sign(r[u]-r[v]):null);
  assert.deepEqual(certain,formula);
  s.certified_pairs+=certain.filter(x=>x!==null).length;
  const total=certain.every(x=>x!==null);
  const order=[0,1,2].sort((a,b)=>r[a]-r[b]);
  const margin=Math.min(...[0,1].map(k=>r[order[k+1]]-r[order[k]]-w[order[k+1]]-w[order[k]]));
  assert.equal(total,margin>0);
  s.exact_total_vs_adjacent_checks++;
  s.certified_all_pairs+=+total;
  s.any_clock_ambiguity+=+certain.some(x=>x===null);
  if(abs.every(x=>x===null||x===0)){
   s.no_absolute_sign_certified++;
   if(certain.some(x=>x!==null)){s.no_absolute_but_relative_certified++;witness??={r,w,abs,certain,margin};}
  }
 }
}
console.log(JSON.stringify({counts:s,witness},null,2));