const t=[5,7,10,20,30],R=n=>Array.from({length:n},(_,i)=>i);
const edge=x=>[1,2,3].map(i=>25*x[i]-(30-t[i])*x[0]-(t[i]-5)*x[4]);
const adj=x=>[1,2,3].map(i=>(t[i+1]-t[i])*(x[i]-x[i-1])-(t[i]-t[i-1])*(x[i+1]-x[i]));
function check(x,s){if(!x)throw Error(s);}
let M=new Map(),N=new Map(),T=new Map(),fixture=null,invariant=0;
for(let n=0;n<5**5;n++){
 let k=n,x=R(5).map(()=>{let r=k%5;k=Math.floor(k/5);return r-2;});
 let a=edge(x),b=adj(x),c=[x[2],a[1]/5].join(",");let s=a.join(),u=b.join();
 if(M.has(s)){
   let y=M.get(s);check(y.u===u,"same quotient");
   check(edge(x.map((v,i)=>v-y.x[i])).every(v=>v===0),"affine equivalence");
 }
 if(N.has(u))check(N.get(u)===s,"reverse quotient");
 M.set(s,{u,x});N.set(u,s);
 const d=T.get(c)||new Map();
 if(!fixture&&d.size&&!d.has(s))fixture={c,first:d.values().next().value,second:{x,a,b}};
 d.set(s,{x,a,b});T.set(c,d);
 for(let i of [-2,0,2])for(let j of [-3,0,3]){
  let y=x.map((v,k)=>v+i+j*t[k]);
  check(edge(y).join()===s&&adj(y).join()===u,"affine invariance");invariant++;
 }
}
console.log(JSON.stringify({words:5**5,affine_checks:invariant,exact_shape_states:M.size,short_witness_classes:T.size,short_witness_collisions:[...T.values()].filter(x=>x.size>1).length,fixture},null,2));
