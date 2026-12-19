const assert = (x) => {if(!x) throw Error("invariant")};
function seen(symbols, delays) {
 const packets=delays.map((d,i)=>d===null?null:{i,time:i+d}).filter(Boolean).sort((a,b)=>a.time-b.time||b.i-a.i);
 let naive=null, prefix=null, k=0;
 const got=new Set();
 for(const {i,time} of packets) {
  got.add(i);
  if(!naive&&symbols[i]!==0) naive={symbol:symbols[i],time};
  while(got.has(k)) {
   if(!prefix&&symbols[k]!==0) prefix={symbol:symbols[k],time};
   k++;
  }
 }
 return [naive,prefix,packets.at(-1)?.time];
}
function main() {
 const out={runs:0,naive_wrong:0,prefix_wrong:0,extra_wait:{},after_last_packet:0};
 for(let a=0;a<3;a++) for(let b=0;b<3;b++) if(a!==b) {
  const x=[0,0,0]; x[a]=1;x[b]=-1;
  const target=x.find(s=>s!==0);
  for(let n=0;n<8;n++) {
   const d=[0,1,2].map(j=>(n>>j)&1);
   const [u,p,last]=seen(x,d);
   assert(u&&p);
   out.runs++;
   out.naive_wrong+=u.symbol!==target;
   out.prefix_wrong+=p.symbol!==target;
   out.after_last_packet+=p.time>last;
   const wait=p.time-u.time;
   assert(wait>=0);
   out.extra_wait[wait]=(out.extra_wait[wait]??0)+1;
  }
 }
 const [naive,prefix]=seen([1,-1,0],[null,0,0]);
 assert(naive.symbol===-1&&!prefix);
 return out;
}
const a=JSON.stringify(main());
assert(a===JSON.stringify(main()));
console.log(a);
