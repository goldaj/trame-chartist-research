const pop=n=>n.toString(2).replaceAll("0","").length;
const first=(a,b)=>{let k=0;for(let i=0;i<6;i++)if(((a|b)>>i&1)&&++k===3)return i+1;return 7;};
const aMask=21,bMask=42;
const groups=new Map(),more=new Map(), worlds=[];
function put(m,k,f){if(!m.has(k))m.set(k,new Set);m.get(k).add(f);}
for(let a=0;a<64;a++)for(let b=0;b<64;b++){
 const obs=[a&aMask,b&bMask].join(":");
 const enriched=[obs,pop(a),pop(b)].join(":");
 const truth=first(a,b),zero=first(a&aMask,b&bMask);
 if(zero<truth)throw Error("zero fill made the crossing earlier");
 put(groups,obs,truth);put(more,enriched,truth);
 worlds.push({obs,enriched,truth,zero});
}
const out={worlds:worlds.length,observed_signatures:groups.size,end_signatures:more.size,unique_before:0,unique_after:0,new_certificates:0,zero_misses_closed:0,zero_delays_closed:0,initial_noncontiguous:0,end_noncontiguous:0};
function holes(s){return Math.max(...s)-Math.min(...s)+1>s.size;}
for(const s of groups.values())out.initial_noncontiguous+=+holes(s);
for(const [k,s] of more){
 const q=groups.get(k.split(":").slice(0,2).join(":"));
 if([...s].some(t=>!q.has(t)))throw Error("enrichment expanded support");
 out.end_noncontiguous+=+holes(s);
}
for(const {obs,enriched,truth,zero} of worlds){
 const old=groups.get(obs),recent=more.get(enriched);
 out.unique_before+=+(old.size===1);
 out.unique_after+=+(recent.size===1);
 out.new_certificates+=+(recent.size===1&&old.size>1);
 out.zero_misses_closed+=+(truth<7&&zero===7);
 out.zero_delays_closed+=+(truth<zero&&zero<7);
}
console.log(JSON.stringify(out,null,2));
