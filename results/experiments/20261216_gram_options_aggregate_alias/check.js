const maps=Array.from({length:4},()=>new Map());
const sign=Math.sign,N=6;
let collision,qual=0;
function add(m,key,x,y){
 const v=m.get(key)??{n:0,a:new Set(),o:new Set(),sample:new Map()};
 v.n++;v.a.add(x);v.o.add(y);m.set(key,v);return v;
}
for(let n=0;n<6**N;n++){
 let C=0,dc=0,dp=0,p=0,q=n;
 for(let j=0;j<N;j++){
  const t=q%6; q=Math.floor(q/6);
  const x=t%3-1;
  if(t<3){C++;dc+=x;}else{p++;dp+=x;}
 }
 const O=dc+dp;
 if(C+p!==N||Math.abs(dc)>C||Math.abs(dp)>p)throw Error("volume conservation");
 const a=sign(C-p),b=sign(dc-dp);
 if(sign(p-C)!==-a||sign(dp-dc)!==-b)throw Error("symmetry");
 const V=[N,[N,O].join(","),[N,O,C].join(","),[N,O,C,dc].join(",")];
 V.forEach((v,i)=>{const s=add(maps[i],v,a,b);if(i===2&&!s.sample.has(b))s.sample.set(b,{C,p,dc,dp,O});});
}
for(const v of maps[2].values())if(v.sample.has(-1)&&v.sample.has(1)){
 qual+=v.n;if(!collision){collision=[v.sample.get(-1),v.sample.get(1)];}
}
const measures=maps.map(m=>({signatures:m.size,known_activity:[...m.values()].reduce((s,c)=>s+(c.a.size===1?c.n:0),0),known_oi:[...m.values()].reduce((s,c)=>s+(c.o.size===1?c.n:0),0)}));
console.log(JSON.stringify({scenarios:6**N,measures,opposite_oi_possible:qual,collision},null,2));
