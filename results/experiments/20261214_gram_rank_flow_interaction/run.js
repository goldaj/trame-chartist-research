const perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(w=>[x,...w]));
const A=perm([0,1,2,3]),Z=Array.from({length:16},(_,m)=>[0,1,2,3].map(i=>(m>>i)&1?1:-1));
const check=(v,s)=>{if(!v)throw Error(s)};
function values(a,b,z){
 let P=0,V=0,D=0,I=0;
 for(let j=1;j<z.length;j++)for(let i=0;i<j;i++){
   let x=Math.sign(a[j]-a[i]),y=Math.sign(b[j]-b[i]);
   P+=x*z[j];V+=y*z[j];D+=(y-x)*z[j];I+=x*y*z[j];
 }
 return {P,V,D,I};
}
let groups=new Map(),fixture,rows=0;
for(let z of Z)for(let a of A)for(let b of A){
 let v=values(a,b,z);check(v.D===v.V-v.P,"additive exactly");
 check(values(a.map(x=>2**x),b.map(y=>1+3*y),z).I===v.I,"rank invariant");
 let key=[...z,v.P,v.V].join(),xs=groups.get(key)||new Map();
 if(xs.size&&!xs.has(v.I)&&!fixture){fixture={z,first:xs.values().next().value,second:{a,b,v}}}
 xs.set(v.I,{a,b,v});groups.set(key,xs);rows++;
}
let u=[0,1,2,3],v=[1,0,2,3],z=[1,1,1,1];
const I=(a,b)=>values(a,b,z).I;
let rectangle=I(u,u)-I(u,v)-I(v,u)+I(v,v);check(rectangle===4,"mixed difference");
console.log(JSON.stringify({rows,cells:groups.size,ambiguous:[...groups.values()].filter(x=>x.size>1).length,rectangle,fixture},null,2));
