const A=[-1,0,1,null];
function close(w,end){
  const x=w.slice(end-4,end);
  if(x.length!==4||x.includes(null))return null;
  return Math.sign(x.reduce((s,v)=>s+v,0));
}
function join(a){
 if(a.includes(null))return null;
 return a[0]!==0&&a.every(z=>z===a[0])?a[0]:0;
}
function grids(w,t){
 return join([0,1,2,3].map(p=>close(w,t-(t-p+4)%4)));
}
function slope(w,t){
 const signs=Array.from({length:t-3},(_,k)=>close(w,k+4));
 return join(signs.slice(-4));
}
function emit(w,method){
 for(let t=7;t<=w.length;t++){const s=method(w,t);if(s)return [t,s];}
 return null;
}
let checked=0,closures=0,lateWitness=0,erased=0,example=null;
for(let a=0;a<4**8;a++){
 let k=a,w=[];
 for(let i=0;i<8;i++){w.push(A[k%4]);k=Math.floor(k/4);}
 for(let t=7;t<=8;t++){
  const g=grids(w,t),s=slope(w,t);
  if(g!==s)throw Error("alias mismatch");
  checked++;if(g===null)erased++;
  if(g===0&&close(w,t)!==0&&close(w,t)!==null){lateWitness++;example??={prefix:w.slice(0,t),last_H4:close(w,t),consensus:g};}
 }
 const x=emit(w,grids),y=emit(w,slope);
 if(JSON.stringify(x)!==JSON.stringify(y))throw Error("token mismatch");
 if(x){
   closures++;
   for(const z of A)if(JSON.stringify(emit([...w,z],grids))!==JSON.stringify(x))throw Error("changed closed token");
 }
}
console.log(JSON.stringify({words:4**8,checked,closures,erased,last_H4_is_not_enough:lateWitness,example},null,2));
