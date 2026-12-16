const all=[];
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)all.push([i,j]);
const maps=Array.from({length:4},()=>new Map());
const out={cases:0,zero_center:0,zero_center_sync:0,zero_center_mixed:0,collision_samples:{}};
const sign=Math.sign;
function add(m,key,x,p){
 const v=m.get(key)??{n:0,mixed:new Set(),order:new Set()};
 v.n++;v.mixed.add(x);v.order.add(p);m.set(key,v);
}
for(const a of all)for(const b of all){
 const l=b.map((v,i)=>v-a[i]), [x,y]=l, sa=l.map(sign), ord=sa.join(",");
 const sk=a.map((v,i)=>sign(v-b[i]));
 if(sk.some((v,i)=>v!==-sa[i]))throw Error("swap");
 const rev=v=>v.map(t=>7-t).reverse();
 if(rev(b).map((v,i)=>sign(v-rev(a)[i])).some((v,i)=>v!==-sa[1-i]))throw Error("reflection");
 const shift=x+y,d=Math.abs(x)+Math.abs(y),mix=x*y<0;
 const neg=sa.filter(s=>s<0).length,pos=sa.filter(s=>s>0).length;
 const key=[""+shift,[shift,d].join(","),[neg,pos].join(","),ord];
 for(let i=0;i<4;i++)add(maps[i],key[i],mix,ord);
 if(shift===0){out.zero_center++;out.zero_center_sync+=+(d===0);out.zero_center_mixed+=+mix;}
 if(shift===0&&d===2&&!out.collision_samples[ord])out.collision_samples[ord]={a,b,shift,d};
 out.cases++;
}
out.metrics=maps.map(m=>({signatures:m.size,known_mixed:[...m.values()].reduce((s,c)=>s+(c.mixed.size===1?c.n:0),0),known_order:[...m.values()].reduce((s,c)=>s+(c.order.size===1?c.n:0),0)}));
if(out.zero_center!==out.zero_center_sync+out.zero_center_mixed)throw Error("zero sum cases");
console.log(JSON.stringify(out,null,2));
