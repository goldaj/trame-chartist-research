// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const mark=(u,d)=>u>=3*d?1:u<=-3*d?-1:0;
function run(w,g,nod=false){
 let a=w[0],b=w[0],c=1,t=0,token=null,fastFirst=null,slowFirst=null,fastOnly=0,slowOnly=0,both=0;
 for(let i=1;i<w.length;i++){
  const d=g[i-1];t+=d;
  if(nod){a+=w[i];b+=w[i];}else{
   a*=2**d;b*=3**d;c*=4**d;a+=w[i]*c;b+=w[i]*c;
  }
  assert(Number.isSafeInteger(a)&&Number.isSafeInteger(b)&&Number.isSafeInteger(c));
  const A=mark(a,c),B=mark(b,c);if(A)fastFirst??=[i+1,t,A];if(B)slowFirst??=[i+1,t,B];
  if(A&&B===A){both++;token??=[i+1,t,A];}
  else {fastOnly+=+!!A;slowOnly+=+!!B;}
 }
 return {token,fastFirst,slowFirst,fastOnly,slowOnly,both};
}
const G=new Map(),res={scanned:0,closed:0,diff_from_fast_first:0,diff_from_slow_first:0,uniform_closed:0,nod_closed:0,reverse_duration_closed:0,different_event_uniform:0,different_time_uniform:0,different_event_reverse:0,fast_alone_events:0,slow_alone_events:0,both_events:0,changing_direction_under_reversal:0,prefix_checks:0,witness_classes:0,ambiguous_witness_classes:0};
const ord=t=>t?[t[0],t[2]].join(","):"";
const tm=t=>t?[t[1],t[2]].join(","):"";
let fastExample=null;
for(let i=0;i<1024;i++){
 let n=i;const w=Array.from({length:5},()=>{const v=[-2,-1,1,2][n%4];n>>=2;return v;});
 for(let j=0;j<16;j++){
  const d=Array.from({length:4},(_,k)=>1+((j>>k)&1));const r=run(w,d);
  const a=run(w,[1,1,1,1]).token,b=run(w,d,true).token,c=run(w,d.slice().reverse()).token;
  res.diff_from_fast_first+=+(ord(r.token)!==ord(r.fastFirst));res.diff_from_slow_first+=+(ord(r.token)!==ord(r.slowFirst));res.scanned++;res.closed+=+!!r.token;res.uniform_closed+=+!!a;res.nod_closed+=+!!b;res.reverse_duration_closed+=+!!c;
  res.different_event_uniform+=+(ord(r.token)!==ord(a));res.different_time_uniform+=+(tm(r.token)!==tm(a));
  res.different_event_reverse+=+(ord(r.token)!==ord(c));res.changing_direction_under_reversal+=+(r.token&&c&&r.token[2]!==c[2]||false);
  res.fast_alone_events+=r.fastOnly;res.slow_alone_events+=r.slowOnly;res.both_events+=r.both;
  if(r.fastOnly&&!fastExample)fastExample={w,d,r};
  for(let k=1;k<=5;k++){
   const h=run(w.slice(0,k),d.slice(0,k-1)).token;
   assert.equal(JSON.stringify(h),JSON.stringify(r.token&&r.token[0]<=k?r.token:null));res.prefix_checks++;
  }
  const key=JSON.stringify([w,d.reduce((a,b)=>a+b)]),g=G.get(key)??new Map();
  if(!g.has(ord(r.token)))g.set(ord(r.token),d);
  G.set(key,g);
 }
}
res.witness_classes=G.size;
const amb=[...G].filter(([k,g])=>g.size>1);
res.ambiguous_witness_classes=amb.length;
console.log(JSON.stringify({counts:res,fastExample,example:{witness:JSON.parse(amb[0][0]),orders:[...amb[0][1]]}},null,2));