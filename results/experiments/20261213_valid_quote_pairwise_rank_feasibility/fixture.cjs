// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");const seg=[];
for(let a=0;a<4;a++)for(let b=a+1;b<=4;b++)seg.push([a,b]);
const paths=Array.from({length:81},(_,i)=>{let n=i;return Array.from({length:4},()=>{const v=n%3-1;n=Math.floor(n/3);return v;});});
const vals=Array.from({length:27},(_,i)=>{let n=i;return Array.from({length:3},()=>{const v=n%3-1;n=Math.floor(n/3);return v;});});
const permutations=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const s={fixtures:0,paths_checked:0,pairwise_possible_orders:0,orders_exact:0,phantom_orders:0,fixtures_with_phantom:0,fixtures_no_exact_strict_order:0,fixtures_no_exact_but_some_pairwise:0,guaranteed_cycles:0};let witness=null,allPhantom=null;
for(const a of seg)for(const b of seg)for(const c of seg){
 const S=[a,b,c];
 const offsets=paths.map(p=>S.map(([l,r])=>p.slice(l,r).reduce((a,b)=>a+b,0)));
 for(const base of vals){
  const pair=Array.from({length:3},()=>[false,false,false]),strict=new Set(),guar=Array.from({length:3},()=>[true,true,true]);
  const repr=new Map();
  offsets.forEach((v,p)=>{
   s.paths_checked++;const z=v.map((x,j)=>x+base[j]);
   for(let i=0;i<3;i++)for(let k=0;k<3;k++){
    pair[i][k]||=z[i]>z[k];guar[i][k]&&=z[i]>z[k];
    if(z[i]>z[k]&&!repr.has(i+","+k))repr.set(i+","+k,paths[p]);
   }
   for(const [u,v,w] of permutations)if(z[u]>z[v]&&z[v]>z[w])strict.add([u,v,w].join(","));
  });
  const pr=permutations.filter(([u,v,w])=>pair[u][v]&&pair[u][w]&&pair[v][w]);
  for(const p of strict)assert(pr.some(x=>x.join(",")===p));
  const ph=pr.filter(x=>!strict.has(x.join(",")));
  s.fixtures++;s.pairwise_possible_orders+=pr.length;s.orders_exact+=strict.size;s.phantom_orders+=ph.length;
  s.guaranteed_cycles+=+(guar[0][1]&&guar[1][2]&&guar[2][0]||guar[1][0]&&guar[2][1]&&guar[0][2]);
  s.fixtures_no_exact_strict_order+=+(strict.size===0);
  if(ph.length){
   s.fixtures_with_phantom++;
   const [u,v,w]=ph[0];const r={windows:S,base,suggested:ph[0],exact:[...strict],separate_witnesses:[[u,v],[u,w],[v,w]].map(([i,k])=>({pair:[i,k],path:repr.get(i+","+k)}))};
   witness??=r;
   if(!strict.size){s.fixtures_no_exact_but_some_pairwise++;allPhantom??=r;}
  }
 }
}
assert.equal(s.guaranteed_cycles,0);
console.log(JSON.stringify({counts:s,witness,allPhantom},null,2));