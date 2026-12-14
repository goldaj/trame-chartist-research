const perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(w=>[x,...w]));
const A=perm([0,1,2,3]),Z=Array.from({length:16},(_,m)=>[0,1,2,3].map(i=>(m>>i)&1?1:-1));
function I(a,b,z){
 let s=0;for(let j=1;j<z.length;j++)for(let i=0;i<j;i++)s+=Math.sign(a[j]-a[i])*Math.sign(b[j]-b[i])*z[j];return s;
}
let hist={},cells=0,threshold=0;
for(let a of A)for(let z of Z){
 const v=A.map(b=>I(a,b,z));
 if(v.reduce((x,y)=>x+y)!==0||A.some((b,i)=>I(a,b.map(n=>3-n),z)!==-v[i]))throw Error("symmetry");
 const p=v.map(x=>v.filter(y=>Math.abs(y)>=Math.abs(x)).length);
 const m=Math.min(...p);
 if(m<2)throw Error("inclusive tail");
 cells++;threshold+=+(m/24<=.05);hist[m]=(hist[m]||0)+1;
}
console.log(JSON.stringify({cells,threshold,minTailCountHistogram:hist,perCell:24},null,2));
