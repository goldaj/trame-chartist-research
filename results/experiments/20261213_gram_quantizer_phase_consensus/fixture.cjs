// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const q=(p,o)=>Math.floor((p-o)/4);
function run(w){
 let price=0,lo=0,hi=0,seal=[null,null,null,null],token=null;
 const trace=[0];
 for(let i=0;i<w.length;i++){
  price+=w[i];trace.push(price);
  const which=price<lo?-1:price>hi?1:0;
  lo=Math.min(lo,price);hi=Math.max(hi,price);
  for(let o=0;o<4;o++)if(!seal[o]&&q(hi,o)-q(lo,o)>=2)seal[o]=[i+1,which];
  if(!token&&seal.every(Boolean)){
   const h=[-2,0,2].map(z=>w.slice(0,i+1).filter(u=>u===z).length);
   token={key:[i+1,h,lo,hi,price,which],seal:seal.slice()};
  }
 }
 return {token,trace};
}
const res={words:6561,closed:0,raw_range_mismatches:0,direct_checks:0,key_classes:0,key_classes_with_timing_variation:0,key_classes_with_order_variation:0,key_classes_with_pure_order_variation:0,closed_with_ties:0,closed_all_tied:0,keys_with_half_tick_class_always_tied:0};
const G=new Map();let example=null;
for(let i=0;i<6561;i++){
 let n=i;const w=Array.from({length:8},()=>{const v=(n%3-1)*2;n=Math.floor(n/3);return v;}).reverse();
 const {token:t,trace}=run(w);
 let k0=0;
 for(let j=1;j<=8;j++){
  const p=trace.slice(0,j+1);
  if(!k0&&Math.max(...p)-Math.min(...p)>=8)k0=j;
  const r=run(w.slice(0,j)).token;
  assert.equal(JSON.stringify(r),JSON.stringify(t&&t.key[0]<=j?t:null));res.direct_checks++;
 }
 res.raw_range_mismatches+=+(k0!==(t?.key[0]??0));
 if(!t)continue;
 res.closed++;
 const times=t.seal.map(a=>a[0]);const A=[...new Set(times)].sort((a,b)=>a-b);
 res.closed_with_ties+=+(A.length<4);res.closed_all_tied+=+(A.length===1);
 assert.equal(times[1],times[2]);assert.equal(times[0],times[3]);
 const order=t.seal.map(([j,s])=>[A.indexOf(j),s]);
 const key=JSON.stringify(t.key),g=G.get(key)??{timing:new Set(),order:new Map(),pure:new Set()};
 g.timing.add(JSON.stringify(t.seal));g.pure.add(JSON.stringify(times.map(j=>A.indexOf(j))));const s=JSON.stringify(order);
 if(!g.order.has(s))g.order.set(s,w.slice(0,t.key[0]));
 G.set(key,g);
}
res.key_classes=G.size;
for(const [k,g] of G){
 res.key_classes_with_timing_variation+=+(g.timing.size>1);
 res.key_classes_with_order_variation+=+(g.order.size>1);res.key_classes_with_pure_order_variation+=+(g.pure.size>1);
 if(g.order.size>1&&!example)example={witness:JSON.parse(k),orders:[...g.order].slice(0,2)};
}
res.keys_with_half_tick_class_always_tied=G.size;
console.log(JSON.stringify({counts:res,example},null,2));