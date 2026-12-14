const N=10,T=3;
function summarize(w){
 let net=0,min=0,max=0; const first={0:0};
 for(let i=0;i<w.length;i++){net+=w[i];min=Math.min(min,net);max=Math.max(max,net); if(first[net]===undefined)first[net]=i+1;}
 return {net,min,max,first,n:w.length};
}
function hit(f,i=0){
 const lo=f[-T]??Infinity,hi=f[T]??Infinity;
 return !Number.isFinite(Math.min(lo,hi))?'none':(lo<hi?'-':'+')+(i+Math.min(lo,hi));
}
function combine(a,b){
 const first={...a.first};
 for(const [k,v] of Object.entries(b.first)) {const j=+k+a.net;if(first[j]===undefined)first[j]=a.n+v;}
 return {net:a.net+b.net,min:Math.min(a.min,a.net+b.min),max:Math.max(a.max,a.net+b.max),first,n:a.n+b.n};
}
const worlds=[new Map(),new Map()];
const out={total:3**N,has:0,endpoint_misses:0,endpoint_wrong_sign:0,bounded_single_errors:0,merge_full_errors:0,merge_bounded_unknown:0,merge_bounded_errors:0,compatible:[]};
for(let k=0;k<out.total;k++){
 let w=Array.from({length:N},(_,i)=>(Math.floor(k/3**i)%3)-1), f=summarize(w), a=summarize(w.slice(0,4)),b=summarize(w.slice(4));
 let value=0,raw='none';
 for(let i=0;i<w.length;i++){value+=w[i];if(Math.abs(value)>=T){raw=(value>0?'+':'-')+(i+1);break;}}
 let sg=raw[0], e=Math.abs(f.net)<T?'n':f.net<0?'-':'+';
 if(raw!=='none')out.has++;
 if(raw!=='none'&&e==='n')out.endpoint_misses++;
 if(e!=='n'&&e!==sg)out.endpoint_wrong_sign++;
 for(const [m,s] of [[worlds[0],String(f.net)],[worlds[1],[f.net,f.min,f.max].join(',')]]){
   const o=m.get(s)??{n:0,v:new Set()};o.n++;o.v.add(raw);m.set(s,o);
 }
 if(hit(f.first)!==raw)out.bounded_single_errors++;
 const g=combine(a,b);
 if(hit(g.first)!==raw||g.net!==f.net||g.min!==f.min||g.max!==f.max)out.merge_full_errors++;
 let cb=hit(a.first);
 if(cb==='none'){
    const lo=-T-a.net,hi=T-a.net;
    const needs=(b.min<=lo && Math.abs(lo)>T)||(b.max>=hi && Math.abs(hi)>T);
    if(needs)cb='unknown';
    else cb=hit({[-T]:b.first[lo],[T]:b.first[hi]},a.n);
 }
 if(cb==='unknown')out.merge_bounded_unknown++;
 else if(cb!==raw)out.merge_bounded_errors++;
}
for(const m of worlds){
 const c={sign_ambiguous_worlds:0,presence_ambiguous_worlds:0,rank_or_sign_ambiguous_worlds:0,summary_count:m.size};
 for(const o of m.values()){
   if(o.v.has('none')&&o.v.size>1)c.presence_ambiguous_worlds+=o.n;
   if(new Set([...o.v].map(v=>v[0])).size>1)c.sign_ambiguous_worlds+=o.n;
   if(o.v.size>1)c.rank_or_sign_ambiguous_worlds+=o.n;
 }
 out.compatible.push(c);
}
if(out.bounded_single_errors||out.merge_full_errors||out.merge_bounded_errors)throw Error('certificate failed');
console.log(JSON.stringify(out,null,2));
