// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");const pairs=[[0,1],[0,2],[1,2]];
let aex=null,bex=null;
const s={fixtures:0,configurations:0,certified_pairs_exact:0,certified_pairs_naive_synchronous:0,certified_pairs_naive_independent:0,false_sync_pair:0,lost_independent_pair:0,total_exact:0,total_sync:0,total_independent:0,false_sync_total:0,lost_independent_total:0};
for(let i=0;i<125;i++){
 let n=i;const r=Array.from({length:3},()=>{const x=n%5-2;n=Math.floor(n/5);return x;});
 for(let j=0;j<8;j++){
  const w=[0,1,2].map(k=>(j>>k)&1);
  for(let m=0;m<27;m++){
   let z=m;const age=Array.from({length:3},()=>{const x=z%3;z=Math.floor(z/3);return x;});
   const possible=pairs.map(()=>new Set());
   for(let g=-1;g<=1;g++)for(let h=-1;h<=1;h++){
    const G=[0,g,g+h];
    for(let a=-w[0];a<=w[0];a++)for(let b=-w[1];b<=w[1];b++)for(let c=-w[2];c<=w[2];c++){
      const l=r.map((v,k)=>v+G[age[k]]+[a,b,c][k]);s.configurations++;
      pairs.forEach(([u,v],k)=>possible[k].add(Math.sign(l[u]-l[v])));
    }
   }
   const e=possible.map(a=>a.size===1&&!a.has(0)?[...a][0]:0);
   const p=(u,v,k)=>Math.abs(r[u]-r[v])>w[u]+w[v]+k?Math.sign(r[u]-r[v]):0;
   const ex=pairs.map(([u,v])=>p(u,v,Math.abs(age[u]-age[v]))),sync=pairs.map(([u,v])=>p(u,v,0)),ind=pairs.map(([u,v])=>p(u,v,age[u]+age[v]));
   assert.deepEqual(e,ex);s.fixtures++;
   const ord=[0,1,2].sort((a,b)=>r[a]-r[b]);
   const cut= [0,1].every(k=>p(ord[k],ord[k+1],Math.abs(age[ord[k]]-age[ord[k+1]]))!==0);
   assert.equal(cut,ex.every(Boolean));
   for(let k=0;k<3;k++){
    s.certified_pairs_exact+=+!!ex[k];s.certified_pairs_naive_synchronous+=+!!sync[k];s.certified_pairs_naive_independent+=+!!ind[k];
    if(sync[k]&&!ex[k]){s.false_sync_pair++;aex??={r,w,age,pair:pairs[k],possible:[...possible[k]]};}
    if(ex[k]&&!ind[k]){s.lost_independent_pair++;bex??={r,w,age,pair:pairs[k],possible:[...possible[k]]};}
   }
   const A=ex.every(Boolean),B=sync.every(Boolean),C=ind.every(Boolean);
   s.total_exact+=+A;s.total_sync+=+B;s.total_independent+=+C;s.false_sync_total+=+(B&&!A);s.lost_independent_total+=+(A&&!C);
  }
 }
}
console.log(JSON.stringify({counts:s,sync_example:aex,independent_example:bex},null,2));