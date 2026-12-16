function first(w){
 let hi=w[0],lo=w[0],down=false;
 for(let j=1;j<w.length;j++){
  const x=w[j];
  if(!down){hi=Math.max(hi,x);if(hi-x>=2){lo=x;down=true;}}
  else {lo=Math.min(lo,x);if(x-lo>=2)return j;}
 }
 return -1;
}
function ohlc(w){return [w[0],Math.max(...w),Math.min(...w),w.at(-1)];}
const maps=[new Map(),new Map(),new Map()];let prefixes=0;
for(let n=0;n<3**8;n++){
 const w=[0];
 for(let j=0;j<8;j++)w.push(w.at(-1)+Math.floor(n/3**j)%3-1);
 const f=first(w),c=ohlc(w);
 const version=[c,[...c,Math.sign(w.indexOf(c[1])-w.indexOf(c[2]))],[...ohlc(w.slice(0,5)),...ohlc(w.slice(4))]];
 for(let j=0;j<version.length;j++){
  const m=maps[j],k=version[j].join(":");
  if(!m.has(k))m.set(k,{n:0,maybe:new Set});
  const r=m.get(k);r.n++;r.maybe.add(f);
 }
 for(let j=1;j<=9;j++){
  if(first(w.slice(0,j))!==(f>=1&&f<j?f:-1))throw Error("future changes cut");
  prefixes++;
 }
}
const replay=maps.map(m=>{
 let out={signatures:m.size,ambiguous:0,ambiguous_paths:0,certain_event_paths:0,certain_none_paths:0,may_or_not:0,max_options:0,noncontiguous:0};
 for(const {n,maybe} of m.values()){
  const is=maybe.size>1;
  out.ambiguous+=+is;
  out.ambiguous_paths+=is?n:0;
  out.certain_event_paths+=!is&&!maybe.has(-1)?n:0;
  out.certain_none_paths+=!is&&maybe.has(-1)?n:0;
  out.may_or_not+=is&&maybe.has(-1)?n:0;
  out.max_options=Math.max(out.max_options,maybe.size);
  const event=[...maybe].filter(x=>x>=0);
  out.noncontiguous+=+(event.length>0&&Math.max(...event)-Math.min(...event)+1>event.length);
 }
 if(out.certain_none_paths+out.certain_event_paths+out.ambiguous_paths!==3**8)throw Error("bad split");
 return out;
});
console.log(JSON.stringify({prefixes,paths:3**8,formats:["ohlc","extreme_order","two_bars"],replay},null,2));
