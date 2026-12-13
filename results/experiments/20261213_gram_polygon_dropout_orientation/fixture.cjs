// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
const dirs=[[1,0],[0,1],[-1,0],[0,-1]],det=([a,b],[c,d])=>a*d-b*c;
const area=p=>p.slice(1).reduce((s,z,i)=>s+det(p[i],z),0);
function calc(w){
 const p=[[0,0]];
 for(const k of w){const [a,b]=p.at(-1),[u,v]=dirs[k];p.push([a+u,b+v]);}
 let first=0,threshold=0,robust=0;const stat=[];
 for(let n=4;n<p.length;n++){
  if(p[n][0]||p[n][1])continue;
  const g=p.slice(0,n+1),A=area(g);
  if(!A)continue;
  if(!first)first=n;
  if(Math.abs(A)>2&&!threshold)threshold=n;
  let ok=true;const ints=[];
  for(let i=1;i+1<n;i++){
   const h=g.slice(0,i).concat(g.slice(i+2));
   const a=A-det(g[i-1],g[i])-det(g[i],g[i+1])-det(g[i+1],g[i+2])+det(g[i-1],g[i+2]);
   assert.equal(a,area(h));ints.push(a);
   if(Math.sign(a)!==Math.sign(A))ok=false;
  }
  if(ok&&!robust)robust=n;
  stat.push({n,A,ok,ints});
 }
 return {first,threshold,robust,stat};
}
const g=new Map(),res={scanned:4096,first:0,threshold:0,robust:0,threshold_agreement:0,first_later:0,robust_only:0,threshold_only:0,prefix_checks:0,terminal_groups:0,terminal_groups_ambiguous:0};
let example;
for(let i=0;i<4096;i++){
 const w=Array.from({length:6},(_,j)=>(i>>(2*(5-j)))&3),r=calc(w);
 for(const k of ["first","threshold","robust"])res[k]+=+!!r[k];
 res.threshold_agreement+=+(r.threshold===r.robust);
 res.first_later+=+(r.robust>r.first);
 res.robust_only+=+!!(r.robust&&!r.threshold);
 res.threshold_only+=+!!(r.threshold&&!r.robust);
 if(r.threshold&&!r.robust&&!example)example={w,...r};
 for(let j=1;j<=6;j++){
  const t=calc(w.slice(0,j));
  for(const k of ["first","threshold","robust"])assert.equal(t[k],r[k]<=j?r[k]:0);
  res.prefix_checks+=3;
 }
 for(const v of r.stat){
  const u=w.slice(0,v.n),hist=[0,0,0,0];for(const k of u)hist[k]++;
  const key=JSON.stringify([v.n,u[0],u.at(-1),hist,v.A]);
  const c=g.get(key)??new Set();c.add(v.ok);g.set(key,c);
 }
}
res.terminal_groups=g.size;res.terminal_groups_ambiguous=[...g.values()].filter(x=>x.size>1).length;
console.log(JSON.stringify({counts:res,example},null,2));