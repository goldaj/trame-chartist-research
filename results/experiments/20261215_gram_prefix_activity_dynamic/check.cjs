function run(){
let P=[[]];for(let i=0;i<6;i++)P=P.flatMap(p=>[-2,-1,0,1,2].map(x=>[...p,x]));
function state(p){let u=0,d=0,h=0,l=0,x=0,i=0,j=0;
 for(let k=0;k<p.length;k++){let a=p[k];u+=Math.max(0,a);d+=Math.max(0,-a);x+=a;
  if(x>h){h=x;i=k+1;}if(x<l){l=x;j=k+1;}}
 return {u,d,h,l,x,ord:Math.sign(i-j)};
}
function T(p){let a=p.filter(Boolean).slice(0,2);return a.length===2?(Math.sign(a[0])===Math.sign(a[1])?5:6):null;}
P=[...new Map(P.map(q=>{const r=q.slice(0,T(q.slice(0,5))??6);return [r.join(","),r];})).values()].filter(q=>{const a=state(q);return a.u<=3&&a.d<=3;});
const refs=new Map();
for(const q of P){const f=state(q).ord;for(let k=0;k<q.length;k++){
  const s=q.slice(0,k).join(",");
  const a=refs.get(s)??new Set();a.add(f);refs.set(s,a);
}}
function cert(p,opt){
  const a=state(p),N=opt==="naive"?5:T(p)??6,n=N-p.length;
  const u=Math.min(2*n,opt==="time"?Infinity:3-a.u),d=Math.min(2*n,opt==="time"?Infinity:3-a.d);
  if(a.ord<0&&a.x+u<=a.h)return -1;
  if(a.ord>0&&a.x-d>=a.l)return 1;
  return null;
}
const R={};
for(const m of ["true","combined","time","naive"]){
 const r={yes:0,false:0,depth:Array(6).fill(0)};for(const z of P){const y=state(z).ord;
  for(let k=0;k<z.length;k++){
   let p=z.slice(0,k),a=refs.get(p.join(",")),q=m==="true"?(a.size===1&&!a.has(0)?[...a][0]:null):cert(p,m);
   if(q!==null){r.yes++;r.false+=+(q!==y);r.depth[k]++;break;}
  }
 } R[m]=r;
}
if(R.combined.false||R.time.false||!R.naive.false)throw Error("invariant");
return {total:P.length,cases:R};
}
console.log(JSON.stringify(run(),null,2));
