const run=()=>{
const lengths={fixed:{},dynamic:{},noncausal:{}}, sums={}, sets={};
function* words(w=[]){if(w.length===7){yield w;return;}for(const x of [1,2,3])yield*words([...w,x]);}
function parse(w,mode) {
 const W=[2,2,...w], N=w.length, all=w.reduce((x,y)=>x+y,0);
 let parts=[],anchor=0,mass=0,threshold=0;
 for(let i=0;i<N;i++){if(anchor===i){threshold=mode==="fixed"?4:mode==="dynamic"?W[i]+W[i+1]:Math.ceil(all/3);}
  mass+=w[i];if(mass>=threshold){parts.push({end:i+1,len:i+1-anchor,mass,overshoot:mass-threshold});anchor=i+1;mass=0;}
 }
 return {parts,open:mass};
}
for(const mode of Object.keys(lengths)){
 const seen=new Map();let total=0,partsN=0,over=0,remain=0,zero=0;
 for(const w of words()){const p=parse(w,mode);total++;partsN+=p.parts.length;remain+=p.open;zero+=p.open===0;
  if(p.parts.reduce((n,x)=>n+x.mass,p.open)!==w.reduce((n,x)=>n+x,0))throw Error("mass");
  for(const z of p.parts){lengths[mode][z.len]=(lengths[mode][z.len]??0)+1;over+=z.overshoot;}
  for(let n=1;n<7;n++){const key=w.slice(0,n).join(''), cert=p.parts.filter(z=>z.end<=n).map(z=>[z.end,z.mass]).join(';');if(!seen.has(key))seen.set(key,new Set());seen.get(key).add(cert);
   if(mode!=="noncausal"&&cert!==parse(w.slice(0,n),mode).parts.map(z=>[z.end,z.mass]).join(';'))throw Error("prefix");
  }
 }
 sums[mode]={total,partsN,over,remain,zero,prefixes:seen.size,ambiguous:[...seen.values()].filter(s=>s.size>1).length,durations:lengths[mode]};
}
if(sums.noncausal.ambiguous===0)throw Error("missing negative control");
let dir=0;for(const w of words()){if(String(parse(w,"fixed").parts.map(p=>p.end))!==String(parse(w,"dynamic").parts.map(p=>p.end)))dir++;}
return {sums,different_boundary_lists:dir};
};
console.log(JSON.stringify(run(),null,2));
