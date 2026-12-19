// node fixture.js
const base=[1,1,-1,1,-1,-1,1,-1,1,-1];
const N=base.length, objects=base.map((_,k)=>{
 const w=base.slice(k).concat(base.slice(0,k));
 const power=w.map((_,lag)=>w.reduce((s,x,i)=>s+x*w[(i+lag)%N],0));
 return {w,power:[w.filter(x=>x===1).length,...power],y:+(w[0]===1)};
});
if(new Set(objects.map(x=>x.w.join())).size!==N||objects.filter(x=>x.y).length!==N/2)throw Error("fixture");
const out={};
for(const m of [0,1,2,N]){
 const d=new Map();
 for(const x of objects){
  const k=[...x.power,...(m?x.w.slice(-m):[])].join();
  if(!d.has(k))d.set(k,[0,0]);d.get(k)[x.y]++;
 }
 out[m]={alphabet:d.size,correct:[...d.values()].reduce((s,c)=>s+Math.max(...c),0)};
}
if(out[0].alphabet!==1||out[0].correct!==N/2||out[N].correct!==N)throw Error("phase loss failed");
console.log(JSON.stringify(out));