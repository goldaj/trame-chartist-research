"use strict";
const out={paths:3125,models:{}};
const groups={};
for(const k of [2,3])groups[k]={ohlc:new Map(),extreme_dates:new Map(),half_ranges:new Map(),recoded_dates:new Map()};
for(let w=0;w<3125;w++){
 let q=w;const p=[0];for(let i=0;i<5;i++){p.push(p.at(-1)+(q%5-2));q=Math.floor(q/5);}
 const max=Math.max(...p),min=Math.min(...p),base=[0,max,min,p.at(-1)],a=p.indexOf(max),b=p.indexOf(min);
 const halves=[p.slice(0,3),p.slice(3)].flatMap(x=>[Math.min(...x),Math.max(...x)]);
 const feat={ohlc:base,extreme_dates:[...base,a,b],half_ranges:[...base,...halves],recoded_dates:[...base,5-a,5-b]};
 for(const k of [2,3]){
  const i=p.findIndex(v=>Math.abs(v)>=k),label=i<0?"open":[i,Math.sign(p[i])].join(":");
  for(const [m,x] of Object.entries(feat)){
    const f=x.join(","),U=groups[k][m];if(!U.has(f))U.set(f,new Map());
    const Z=U.get(f),v=Z.get(label)??{n:0,p};v.n++;Z.set(label,v);
  }
 }
}
for(const k of [2,3]){
 const O=out.models[k]={};
 for(const [m,U] of Object.entries(groups[k])){
   let pa=0,ps=0,both=0,bs=0,example=null,ns=[];
   for(const [f,v] of U){
      const size=[...v.values()].reduce((s,z)=>s+z.n,0);ns.push(size);
      const classes=new Set([...v.keys()].map(x=>x==="open"?x:x.split(":")[1]));
      if(v.size>1){pa+=size;both++;}if(classes.size>1){ps+=size;bs++;example??={f,paths:[...v.entries()].map(([k,z])=>[k,z.p]).slice(0,6)};}
   }
   ns.sort((a,b)=>a-b);
   O[m]={signatures:U.size,size_q:[0,.25,.5,.75,1].map(q=>ns[Math.floor(q*(ns.length-1))]),
          paths_ambiguous_time_sign:pa,paths_ambiguous_sign:ps,groups_ambiguous_time_sign:both,groups_ambiguous_sign:bs,example};
 }
 for(const n of ["signatures","paths_ambiguous_time_sign","paths_ambiguous_sign","groups_ambiguous_time_sign","groups_ambiguous_sign"])if(O.extreme_dates[n]!==O.recoded_dates[n])throw Error("recoding relabeled info");
}
console.log(JSON.stringify(out,null,2));
