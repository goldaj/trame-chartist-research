function run(){
function order(x,sgn){
 const n=x.length,L=Array(n).fill(1),R=Array(n).fill(1);
 for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(sgn*(x[i]-x[j])>0)L[i]=Math.max(L[i],L[j]+1);
 for(let i=n-1;i>=0;i--)for(let j=i+1;j<n;j++)if(sgn*(x[j]-x[i])>0)R[i]=Math.max(R[i],R[j]+1);
 const max=Math.max(...L);let mask=0;
 for(let i=0;i<n;i++)if(L[i]+R[i]-1===max)mask|=2**i;
 return [max,mask];
}
function cut(x){
 for(let i=5;i<=x.length;i++){
    const [a,A]=order(x.slice(0,i),1),[b,B]=order(x.slice(0,i),-1);
    if(a>=3&&b>=3&&!(A&B))return [i,a,b];
 }
 return [0,0,0];
}
function check(v){if(!v)throw Error("fixture failed")}
const eq=(a,b)=>a.every((v,i)=>v===b[i]);
let closed=0,witness=null,seen=new Map(),lengthSupport=0;
for(let k=0;k<4**7;k++){
 let i=k;const x=Array.from({length:7},()=>{const v=i%4;i=Math.floor(i/4);return v;});
 const z=cut(x),r=cut(x.map(v=>3-v));
 check(eq(z,[r[0],r[2],r[1]]));
 check(eq(z,cut(x.map(v=>3*v+12))));
 if(z[0]){closed++;check(eq(z,cut(x.slice(0,z[0]).concat([0,2]))));}
 const L=order(x,1)[0],D=order(x,-1)[0];lengthSupport+=+(L>=3&&D>=3);
 const key=[...x].sort().join("")+"/"+L+"/"+D;
 const a=seen.get(key);
 if(a&&a[1][0]!==z[0]&&!witness)witness=[a,[x,z],key];
 else if(!a)seen.set(key,[x,z]);
}
let seed=473259, randomWitness=null;
for(let i=0;i<20000&&!randomWitness;i++){
  const path=Array.from({length:12},()=>{seed=(Math.imul(seed,1664525)+1013904223)|0;return (seed>>>21)%16;});
  const z=cut(path);if(z[0])randomWitness=[path,z];
}
let pairedFine=null;
if(randomWitness){
  const [x,z]=randomWitness, ref=[order(x,1)[0],order(x,-1)[0]];
  for(let n=0;n<20000&&!pairedFine;n++){
    const a=[...x];
    for(let i=a.length-1;i>0;i--){seed=(Math.imul(seed,1664525)+1013904223)|0;const j=(seed>>>0)%(i+1);[a[i],a[j]]=[a[j],a[i]];}
    const r=cut(a);if(r[0]!==z[0]&&eq([order(a,1)[0],order(a,-1)[0]],ref))pairedFine=[x,z,a,r,ref];
  }
}
return {words:4**7,lengthSupport,closed,witness,pairedFine};
}
console.log(JSON.stringify(run(), null, 2));
