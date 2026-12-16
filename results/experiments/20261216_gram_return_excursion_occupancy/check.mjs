const N=8;
function parse(x){
 let prev=0,v=0,z=0,min=0,max=0,start=null;const closed=[];
 for(let i=0;i<x.length;i++){
   prev=v;v+=x[i]; min=Math.min(min,v);max=Math.max(max,v);
   if(v===0)z++;
   if(prev===0&&v!==0)start=i;
   if(prev!==0&&v===0){closed.push(i-start+1);start=null;}
 }
 return {root:[min,max,v,closed.length].join(","),z,closed};
}
const out={n:0,forms:{}}, arms={root:new Map(),occupancy:new Map(),duration:new Map()};
let pair=null;const fixture=new Map();
for(let id=0;id<3**N;id++){
 let c=id;const x=Array.from({length:N},()=>{const d=c%3-1;c=Math.floor(c/3);return d;});
 const p=parse(x), k=p.root, o=Number(p.z>=N/2), d=Number((p.closed.at(-1)||0)>=3);
 if(JSON.stringify(parse(x.concat([-1,1,1,-1])).closed.slice(0,p.closed.length))!==JSON.stringify(p.closed))throw Error("suffix leaked");
 out.n++;
 const f=[k,p.z].join("|"),old=fixture.get(f);
 if(!pair&&old&&old.d!==d)pair={same_root:k,zero_closes:p.z,paths:[old.x,x],durations:[old.duration,p.closed.at(-1)]};
 if(!old)fixture.set(f,{x,d,duration:p.closed.at(-1)});
 for(const [arm,key] of Object.entries({root:k,occupancy:k+"|"+o,duration:k+"|"+d})){
   const m=arms[arm],s=m.get(key)||{n:0,o:new Set(),d:new Set()};
   s.n++;s.o.add(o);s.d.add(d);m.set(key,s);
 }
}
for(const [arm,map] of Object.entries(arms)){
 const g=[...map.values()], mass=(p)=>g.filter(p).reduce((a,c)=>a+c.n,0);
 out.forms[arm]={cells:g.length,exact_occupancy_class:mass(c=>c.o.size===1),exact_duration_class:mass(c=>c.d.size===1)};
}
if(!pair)throw Error("no collision");
out.pair=pair;console.log(JSON.stringify(out,null,2));
