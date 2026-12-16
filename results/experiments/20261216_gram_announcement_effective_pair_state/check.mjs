function oracle(A,t){
 const known=A.filter(x=>x.r<=t);
 const active=known.filter(x=>x.e<=t).at(-1)?.id??0;
 const plan=known.find(x=>x.e>t)?.id??0;
 return [active,plan];
}
const out={n:0,calendarOnly:0,lastReceipt:0,greatestEffectiveKnown:0,withPlan:0,planCollisionRows:0};
const B=new Map();
for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let t=0;t<8;t++){
 const A=[{id:1,e:2,r:a},{id:2,e:5,r:b}];
 const seen=A.filter(x=>x.r<=t),[v,p]=oracle(A,t);
 if(oracle(A.filter(x=>x.r<=t),t).join()!==[v,p].join())throw Error("future mutation");
 if(oracle(A.map(x=>x.r>t?{...x,id:x.id+15}:x),t).join()!==[v,p].join())throw Error("future mutation ID");
 out.n++;out.withPlan+=+(p!==0);
 out.calendarOnly+=+((A.filter(x=>x.e<=t).at(-1)?.id??0)!==v);
 out.lastReceipt+=+((seen.slice().sort((x,y)=>x.r-y.r||x.e-y.e).at(-1)?.id??0)!==v);
 out.greatestEffectiveKnown+=+((seen.at(-1)?.id??0)!==v);
 const k=t*3+v,z=B.get(k)??{n:0,options:new Set()};z.n++;z.options.add(p);B.set(k,z);
}
out.planCollisionRows=[...B.values()].filter(z=>z.options.size>1).reduce((a,z)=>a+z.n,0);
if(oracle([{id:1,e:2,r:6},{id:2,e:5,r:4}],6).join()!=="2,0")throw Error("old arrival after B");
console.log(JSON.stringify(out,null,2));
