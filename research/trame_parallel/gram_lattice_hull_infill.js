/* node research/trame_parallel/gram_lattice_hull_infill.js : fixtures only */
const W=5,N=16,P=Array.from({length:N},(_,i)=>[i%4,i>>2]);
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function cross(a,b,c){return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])}
function shape(m){
 const p=P.filter((_,k)=>m>>k&1).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 if(p.length<3)return [0,0,0];
 function half(a){const out=[];for(const x of a){
  while(out.length>=2&&cross(out.at(-2),out.at(-1),x)<=0)out.pop();
  out.push(x);
 }return out.slice(0,-1)}
 const hull=half(p).concat(half(p.slice().reverse()));
 if(hull.length<3)return [0,0,0];
 const edges=hull.map((a,i)=>[a,hull[(i+1)%hull.length]]);
 const A=edges.reduce((s,[a,b])=>s+a[0]*b[1]-a[1]*b[0],0);
 const B=edges.reduce((s,[a,b])=>s+gcd(Math.abs(a[0]-b[0]),Math.abs(a[1]-b[1])),0);
 const I=P.filter(p=>edges.every(([a,b])=>cross(a,b,p)>0)).length;
 const Bb=P.filter(p=>edges.every(([a,b])=>cross(a,b,p)>=0)&&edges.some(([a,b])=>cross(a,b,p)===0)).length;
 if(A<=0||B!==Bb||2*I!==A-B+2)throw Error("lattice mismatch");
 return [A,B,I];
}
function audit(){
 const table=new Array(1<<N);let masks=0,polygons=0;
 function front(s){let m=0,old=[0,0,0];
  for(let i=0;i<s.length;i++){
   m|=1<<s[i];
   if(!table[m]){table[m]=shape(m);masks++;polygons+=+(table[m][0]>0);}
   const z=table[m];
   if(old[0]>0&&z[0]>old[0]&&z[1]===old[1])return {n:i+1,old,z};
   old=z;
  }
  return {n:0};
 }
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<N**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>(4*i))&15),q=front(w);
  counts[q.n]++;rev+=+(q.n!==front(w.slice().reverse()).n);
  if(!witness){
   const key=w.slice().sort((x,y)=>x-y).join(",");
   if(!patterns.has(key))patterns.set(key,[null,null]);
   const g=patterns.get(key);g[+(q.n>0)]??={w,q};
   if(g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
  }
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,N,masks,polygons,words:N**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
